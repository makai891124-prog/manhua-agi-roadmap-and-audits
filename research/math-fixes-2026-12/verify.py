"""Verify committed artifacts in sibling checkouts with a preinstalled Lean toolchain."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import tempfile

TOOLCHAIN = "leanprover/lean4:v4.36.0"
PROOF = "research/math-fixes-2026-12/Proof.lean"


def check_lean(path, fresh):
    """Build each Proof module in isolation. Never reuse another repo's olean."""
    source = path.read_text(encoding="utf-8-sig")
    if re.search(r"\b(sorry|admit|sorryAx|unsafe|native_decide)\b|^\s*axiom\s", source, re.M):
        raise ValueError(f"{path} contains a placeholder or non-kernel shortcut")
    names = re.findall(r"^theorem\s+(\w+)", source, re.M)
    printed = re.findall(r"^#print axioms\s+(\w+)", source, re.M)
    if not names or sorted(names) != sorted(printed):
        raise ValueError(f"Missing theorem or axiom report in {path}")
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "Proof.lean").write_bytes(source.encode("utf-8"))
        env = dict(os.environ, LEAN_PATH=tmp)
        result = subprocess.run(["elan", "run", TOOLCHAIN, "lean", "-DwarningAsError=true", "-o", "Proof.olean",
                                 "Proof.lean"], cwd=tmp, env=env, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, encoding="utf-8")
        print(path.parents[2].name, result.stdout, flush=True)
        result.check_returncode()
        results = re.findall(r"^'[^']*\.(\w+)' (?:does not depend on any axioms|depends on axioms:)",
                             result.stdout, re.M)
        if sorted(results) != sorted(names):
            raise ValueError(f"Unexpected axiom report in {path}")
        if "sorryAx" in result.stdout:
            raise ValueError(path)
        for group in re.findall(r"depends on axioms: \[([^\]]*)\]", result.stdout):
            if set(group.split(", ")) - {"propext", "Quot.sound", "Classical.choice"}:
                raise ValueError(group)
        if fresh:
            subprocess.run(["elan", "run", TOOLCHAIN, "leanchecker", "--fresh", "Proof"],
                           check=True, cwd=tmp, env=env)
    return len(names)


def git(root, *args):
    return subprocess.check_output(["git", "-C", str(root), *args])


def verify(root, item, args):
    repo = root / item["repo"]
    rev = git(repo, "rev-parse", "HEAD").decode().strip()
    if rev != item["commit"]:
        raise ValueError(f"{repo.name} expected {item['commit']}, got {rev}")
    if git(repo, "status", "--porcelain", "--untracked-files=no"):
        raise ValueError(f"Tracked files differ from the commit in {repo}")
    for name, sha in item["sha256"].items():
        if hashlib.sha256(git(repo, "show", "HEAD:" + name)).hexdigest() != sha:
            raise ValueError(f"Unexpected content in {repo / name}")
    if (repo / PROOF).read_text(encoding="utf-8") != git(repo, "show", "HEAD:" + PROOF).decode():
        raise ValueError(f"Proof source differs from Git in {repo}")
    count = check_lean(repo / PROOF, args.fresh)
    if count != item["theorems"]:
        raise ValueError(f"Unexpected theorem count in {repo}")
    return count


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="parent of the seven named repository folders")
    parser.add_argument("--fresh", action="store_true", help="also replay using leanchecker")
    parser.add_argument("--jobs", type=int, default=1)
    args = parser.parse_args()
    items = json.loads(Path(__file__).with_name("manifest.json").read_text(encoding="utf-8"))["projects"]
    with ThreadPoolExecutor(max_workers=args.jobs) as pool:
        total = sum(pool.map(lambda item: verify(args.root.resolve(), item, args), items))
    print(f"Verified {len(items)} pinned repositories and {total} theorem declarations")


if __name__ == "__main__":
    main()
