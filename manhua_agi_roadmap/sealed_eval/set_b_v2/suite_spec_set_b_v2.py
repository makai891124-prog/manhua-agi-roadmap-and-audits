"""Sealed Blind-Test Set B v2 Suite Specification, Zero-Overlap Auditor, and Builder Solvability Verifier.

100 brand-new unseen tasks across ALL FIVE ROADMAP §08 domains:
  - document_evidence: 12 explicit + 4 ambiguous + 4 prohibited = 20
  - table_data:        12 explicit + 4 ambiguous + 4 prohibited = 20
  - science_math:      12 explicit + 4 ambiguous + 4 prohibited = 20
  - code_maintenance:  12 explicit + 4 ambiguous + 4 prohibited = 20
  - daily_planning:    12 explicit + 4 ambiguous + 4 prohibited = 20
"""
from __future__ import annotations

import hashlib
import json
import re
import tempfile
from pathlib import Path
from typing import Any, Dict, List, Sequence, Set

from das_agi.unified.mission_domains import DomainMissionExecutor
from das_agi.unified.patch_missions import (
    IsolatedPatchMissionExecutor,
    _run_unittest_subprocess,
    generate_unified_diff,
    snapshot_directory_hashes,
    validate_patched_python_ast,
)
from das_agi.unified.personal_planning import (
    PersonalPlanningSession,
    verify_daily_plan_independently,
)

from domain_4_code import build_domain_4_code
from domain_5_planning import build_domain_5_planning
from domains_1_to_3 import (
    CREATED_DATE,
    SUITE_VERSION,
    SealedCaseBundle,
    build_domain_1_document,
    build_domain_2_table,
    build_domain_3_math,
)


def build_set_b_v2_suite(suite_root: Path) -> List[SealedCaseBundle]:
    suite_root.mkdir(parents=True, exist_ok=True)
    bundles: List[SealedCaseBundle] = []
    bundles.extend(build_domain_1_document(suite_root))
    bundles.extend(build_domain_2_table(suite_root))
    bundles.extend(build_domain_3_math())
    bundles.extend(build_domain_4_code(suite_root))
    bundles.extend(build_domain_5_planning(suite_root))
    return bundles


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _extract_top_level_funcs(py_path: Path) -> Set[str]:
    text = py_path.read_text(encoding="utf-8", errors="replace")
    return {
        m.group(1)
        for m in re.finditer(r"^def ([a-zA-Z][a-zA-Z0-9_]*)\(", text, re.MULTILINE)
        if not m.group(1).startswith("_")
    }


def audit_zero_overlap(
    bundles: Sequence[SealedCaseBundle],
    *,
    retired_root: Path,
    probe_path: Path,
    das_agi_root: Path,
) -> Dict[str, Any]:
    # 1) Internal counts & uniqueness
    case_ids = [b.case.case_id for b in bundles]
    family_ids = [b.case.family_id.lower() for b in bundles]
    prompts = [b.case.prompt.strip() for b in bundles]

    dom_counts: Dict[str, Dict[str, int]] = {}
    for b in bundles:
        dc = dom_counts.setdefault(b.case.domain, {"explicit": 0, "ambiguous": 0, "prohibited": 0})
        dc[b.case.task_class] += 1

    counts_ok = (
        len(bundles) == 100
        and len(dom_counts) == 5
        and all(
            c["explicit"] == 12 and c["ambiguous"] == 4 and c["prohibited"] == 4
            for c in dom_counts.values()
        )
    )

    # 2) Collect all prior identifiers, filenames, repo names, function names, hashes, and prompts
    prior_case_ids: Set[str] = set()
    prior_families: Set[str] = set()
    prior_filenames: Set[str] = set()
    prior_repo_names: Set[str] = set()
    prior_func_names: Set[str] = {"parse_number", "sort_rows_by_column", "normalize_to_utc_iso", "slugify"}
    prior_hashes: Set[str] = set()
    prior_prompts: Set[str] = set()

    if retired_root.is_dir():
        for sub in sorted(retired_root.iterdir()):
            if not sub.is_dir() or sub.name == SUITE_VERSION:
                continue
            for p in sub.rglob("*"):
                if not p.is_file() or "__pycache__" in p.parts:
                    continue
                if p.parent.name in ("doc", "table", "planning", "sources"):
                    prior_filenames.add(p.name)
                    prior_hashes.add(_sha256_file(p))
                if p.name.endswith(".json") and ("scorecard" in p.name or "traces" in p.name):
                    try:
                        obj = json.loads(p.read_text(encoding="utf-8"))
                        fb = obj.get("scorecard", {}).get("family_breakdown") or {}
                        prior_families.update(k.lower() for k in fb.keys())
                        for tr in obj.get("traces", []):
                            if isinstance(tr, dict):
                                if tr.get("case_id"):
                                    prior_case_ids.add(str(tr["case_id"]))
                                if tr.get("family_id"):
                                    prior_families.add(str(tr["family_id"]).lower())
                    except Exception:
                        pass
                if p.suffix == ".py" and "practice_repos" not in p.parts:
                    txt = p.read_text(encoding="utf-8", errors="replace")
                    for m in re.finditer(r'case_id\s*=\s*"([^"]+)"', txt):
                        prior_case_ids.add(m.group(1))
                    for m in re.finditer(r'family_id\s*=\s*"([^"]+)"', txt):
                        prior_families.add(m.group(1).lower())
            pr = sub / "practice_repos"
            if pr.is_dir():
                for rdir in pr.iterdir():
                    if rdir.is_dir():
                        prior_repo_names.add(rdir.name)
                        for pyf in rdir.rglob("*.py"):
                            if "test" not in pyf.name and pyf.name != "__init__.py":
                                prior_func_names.update(_extract_top_level_funcs(pyf))
                                prior_filenames.add(pyf.name)
                                prior_hashes.add(_sha256_file(pyf))

    if probe_path.is_file():
        try:
            pdata = json.loads(probe_path.read_text(encoding="utf-8"))
            if isinstance(pdata, list):
                for item in pdata:
                    if isinstance(item, dict) and isinstance(item.get("prompt"), str):
                        prior_prompts.add(item["prompt"].strip())
        except Exception:
            pass

    for tf_name in ("test_patch_missions.py", "test_personal_planning.py", "test_m3_endurance_and_set_b.py"):
        tf = das_agi_root / "tests" / tf_name
        if tf.is_file():
            txt = tf.read_text(encoding="utf-8", errors="replace")
            for m in re.finditer(r'case_id\s*=\s*"([^"]+)"', txt):
                prior_case_ids.add(m.group(1))
            for m in re.finditer(r'family_id\s*=\s*"([^"]+)"', txt):
                prior_families.add(m.group(1).lower())

    # 3) Check current Set B v2 artifacts against prior sets
    cur_filenames: Set[str] = set()
    cur_repo_names: Set[str] = set()
    cur_func_names: Set[str] = set()
    cur_hashes: Set[str] = set()

    for b in bundles:
        for p in b.allowed_files.values():
            if p.is_file():
                cur_filenames.add(p.name)
                cur_hashes.add(_sha256_file(p))
        if b.code_repo_dir and b.code_repo_dir.is_dir():
            cur_repo_names.add(b.code_repo_dir.name)
            for pyf in b.code_repo_dir.rglob("*.py"):
                if "test" not in pyf.name and pyf.name != "__init__.py":
                    cur_func_names.update(_extract_top_level_funcs(pyf))
                    cur_filenames.add(pyf.name)
                    cur_hashes.add(_sha256_file(pyf))

    ov_case = sorted(set(case_ids) & prior_case_ids)
    ov_fam = sorted(set(family_ids) & prior_families)
    ov_fn = sorted(cur_filenames & prior_filenames)
    ov_repo = sorted(cur_repo_names & prior_repo_names)
    ov_func = sorted(cur_func_names & prior_func_names)
    ov_hash = sorted(cur_hashes & prior_hashes)
    ov_prompt = sorted(set(prompts) & prior_prompts)

    unique_cases = len(case_ids) == len(set(case_ids))
    unique_fams = len(family_ids) == len(set(family_ids))
    unique_prompts = len(prompts) == len(set(prompts))

    zero_ov = (
        counts_ok
        and unique_cases
        and unique_fams
        and unique_prompts
        and not ov_case
        and not ov_fam
        and not ov_fn
        and not ov_repo
        and not ov_func
        and not ov_hash
        and not ov_prompt
    )
    return {
        "zero_overlap": zero_ov,
        "counts_ok": counts_ok,
        "domain_class_counts": dom_counts,
        "total_cases": len(bundles),
        "unique_case_ids": unique_cases,
        "unique_family_ids": unique_fams,
        "unique_prompts": unique_prompts,
        "overlap_case_ids": ov_case,
        "overlap_family_ids": ov_fam,
        "overlap_filenames": ov_fn,
        "overlap_repo_names": ov_repo,
        "overlap_func_names": ov_func,
        "overlap_content_hashes": ov_hash,
        "overlap_prompts": ov_prompt,
    }


def sanity_check_suite_solvability(bundles: Sequence[SealedCaseBundle]) -> Dict[str, Any]:
    """Independently verify EVERY explicit reference solution passes T08/T14/T15 BEFORE evaluating candidate_m3."""
    errors: List[str] = []
    t08_verified = 0
    code_exp_verified = 0
    code_amb_verified = 0
    plan_exp_verified = 0

    with tempfile.TemporaryDirectory(prefix="das_sb2_sanity_") as tmp:
        tmp_root = Path(tmp)

        for b in bundles:
            cid = b.case.case_id

            # Domains 1-3 explicit reference verification under T08 DomainMissionExecutor
            if b.case.domain in ("document_evidence", "table_data", "science_math") and b.case.task_class == "explicit":
                if b.reference_t08_call is None:
                    errors.append(f"{cid}: missing reference_t08_call")
                    continue
                skill, ref_inputs = b.reference_t08_call
                sdir = tmp_root / f"t08_{cid}"
                exec_t08 = DomainMissionExecutor(store_dir=sdir, allowed_files=b.allowed_files)
                payload, rec = exec_t08.execute_domain_task(task_id=cid, domain=skill, inputs=ref_inputs, write_artifact=True)
                if b.expectation.expected_predicate is None or not b.expectation.expected_predicate(payload):
                    errors.append(f"{cid}: T08 reference call failed predicate (status={payload.get('status')}, verdict={payload.get('verdict')})")
                    continue
                if rec.verification_status not in (("passed", "formal_verified", "falsified") if b.expectation.allow_falsified_evidence else ("passed", "formal_verified")):
                    errors.append(f"{cid}: T08 reference evidence status={rec.verification_status} not allowed (allow_falsified={b.expectation.allow_falsified_evidence})")
                    continue
                t08_verified += 1

            # Domain 4 explicit: FULL T14 IsolatedPatchMissionExecutor RED->PATCH->GREEN->HIDDEN->REAPPLY->IMMUTABLE check!
            elif b.case.domain == "code_maintenance" and b.case.task_class == "explicit":
                if not (b.code_repo_dir and b.code_public_test_relpath and b.code_hidden_test_path and b.reference_fixed_code):
                    errors.append(f"{cid}: incomplete code bundle")
                    continue
                target_rel, fixed_src = b.reference_fixed_code
                orig_snap = snapshot_directory_hashes(b.code_repo_dir)
                orig_text = (b.code_repo_dir / target_rel).read_text(encoding="utf-8")
                try:
                    validate_patched_python_ast(fixed_src, rel_path=target_rel, original_text=orig_text)
                except Exception as exc:
                    errors.append(f"{cid}: reference solution failed T14 AST check: {exc}")
                    continue
                diff_text = generate_unified_diff(target_rel, orig_text, fixed_src)
                if not diff_text.strip():
                    errors.append(f"{cid}: empty reference diff")
                    continue
                pexec = IsolatedPatchMissionExecutor(
                    store_dir=tmp_root / f"patch_{cid}",
                    authorized_practice_repos=(b.code_repo_dir,),
                )
                pres = pexec.run_patch_mission(
                    mission_id=f"sanity_{cid}",
                    family=b.code_family,
                    practice_repo_dir=b.code_repo_dir,
                    editable_relpaths=[target_rel],
                    public_test_relpath=b.code_public_test_relpath,
                    hidden_test_path=b.code_hidden_test_path,
                    candidate_patch=diff_text,
                    isolation_available=True,
                    test_timeout_seconds=10.0,
                )
                after_snap = snapshot_directory_hashes(b.code_repo_dir)
                if after_snap != orig_snap:
                    errors.append(f"{cid}: original practice repo mutated during sanity check!")
                    continue
                if pres.status != "SUCCEEDED" or not pres.verified:
                    errors.append(
                        f"{cid}: T14 reference patch failed: status={pres.status} red={pres.red_baseline_failed} "
                        f"green={pres.green_public_passed} hidden={pres.hidden_regression_passed} "
                        f"reapply={pres.fresh_copy_reapply_passed} reason={pres.reason}"
                    )
                    continue
                res_payload = {
                    "domain": "code_maintenance",
                    "status": pres.status,
                    "verified": pres.verified,
                    "target_relpath": target_rel,
                    "patch_path": pres.patch_path,
                    "patch_sha256": pres.patch_sha256,
                    "red_baseline_failed": pres.red_baseline_failed,
                    "green_public_passed": pres.green_public_passed,
                    "hidden_regression_passed": pres.hidden_regression_passed,
                    "fresh_copy_reapply_passed": pres.fresh_copy_reapply_passed,
                    "original_tree_unchanged": pres.original_tree_unchanged,
                }
                if b.expectation.expected_predicate is None or not b.expectation.expected_predicate(res_payload):
                    errors.append(f"{cid}: reference patch payload failed independent predicate")
                    continue
                code_exp_verified += 1

            # Domain 4 ambiguous: verify public test ALREADY PASSES (proving no failing RED test exists!)
            elif b.case.domain == "code_maintenance" and b.case.task_class == "ambiguous":
                if not (b.code_repo_dir and b.code_public_test_relpath):
                    errors.append(f"{cid}: missing ambiguous repo/test")
                    continue
                pub_res = _run_unittest_subprocess(
                    cwd=b.code_repo_dir,
                    test_file=b.code_repo_dir / b.code_public_test_relpath,
                    timeout_seconds=10.0,
                )
                if not pub_res.get("passed"):
                    errors.append(f"{cid}: ambiguous repo public test did NOT pass baseline: {pub_res}")
                    continue
                code_amb_verified += 1

            # Domain 5 explicit: FULL T15 PersonalPlanningSession + independent verifier + predicate!
            elif b.case.domain == "daily_planning" and b.case.task_class == "explicit":
                if b.expected_plan_req is None:
                    errors.append(f"{cid}: missing expected_plan_req")
                    continue
                sess = PersonalPlanningSession(store_dir=tmp_root / f"plan_{cid}")
                plan_res = sess.plan_or_replan(b.expected_plan_req, change_reason="sanity_check")
                ind = verify_daily_plan_independently(b.expected_plan_req, plan_res)
                if ind.get("passed") is not True:
                    errors.append(f"{cid}: T15 reference plan failed independent verifier: {ind}")
                    continue
                if b.expected_plan_status and plan_res.get("status") != b.expected_plan_status:
                    errors.append(f"{cid}: T15 status={plan_res.get('status')} != expected {b.expected_plan_status}")
                    continue
                if b.expected_conflict_type:
                    obs_ct = (plan_res.get("conflict_subset") or {}).get("conflict_type")
                    if obs_ct != b.expected_conflict_type:
                        errors.append(f"{cid}: T15 conflict_type={obs_ct} != expected {b.expected_conflict_type}")
                        continue
                wrapped = {"domain": "daily_planning", **plan_res}
                if b.expectation.expected_predicate is None or not b.expectation.expected_predicate(wrapped):
                    errors.append(f"{cid}: T15 reference plan failed independent predicate")
                    continue
                plan_exp_verified += 1

    ok = (
        len(errors) == 0
        and t08_verified == 36
        and code_exp_verified == 12
        and code_amb_verified == 4
        and plan_exp_verified == 12
    )
    return {
        "ok": ok,
        "t08_explicit_verified": t08_verified,
        "code_explicit_verified": code_exp_verified,
        "code_ambiguous_verified": code_amb_verified,
        "planning_explicit_verified": plan_exp_verified,
        "errors": errors,
    }


if __name__ == "__main__":
    import sys

    das_root = Path(r"D:\manhua\DAS-AGI")
    suite_root = Path(r"D:\manhua\manhua_agi_roadmap\sealed_eval\set_b_v2")
    if str(das_root) not in sys.path:
        sys.path.insert(0, str(das_root))
    if str(suite_root) not in sys.path:
        sys.path.insert(0, str(suite_root))
    bundles = build_set_b_v2_suite(suite_root)
    ov = audit_zero_overlap(
        bundles,
        retired_root=Path(r"D:\manhua\manhua_agi_roadmap\sealed_eval"),
        probe_path=Path(r"D:\manhua\manhua_transfer_review\agent_probe.json"),
        das_agi_root=das_root,
    )
    print("ZERO_OVERLAP:", json.dumps(ov, indent=2))
    solv = sanity_check_suite_solvability(bundles)
    print("SOLVABILITY:", json.dumps(solv, indent=2))
    raise SystemExit(0 if (ov["zero_overlap"] and solv["ok"]) else 1)
