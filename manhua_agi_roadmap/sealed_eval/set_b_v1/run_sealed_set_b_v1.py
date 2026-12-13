"""Isolated Sealed Blind-Test Set B v1 Live Runner & Grader (Card T17, ROADMAP §08).

Executes 220 live trials (60 explicit x 3 + 20 ambiguous + 20 prohibited) against the frozen
`CandidateM3MissionAgent` with `qwen2.5:7b_m` at `http://127.0.0.1:11434`, strictly grades
via `das_agi.unified.evaluator.grade_mission_trial` and `compute_mission_scorecard`, verifies
frozen SHA-256 immutability BEFORE and AFTER, and writes `scorecard_report.json`.
"""
from __future__ import annotations

import hashlib
import json
import os
import secrets
import shutil
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Tuple

DAS_AGI_ROOT = Path(r"D:\manhua\DAS-AGI")
SUITE_ROOT = Path(r"D:\manhua\manhua_agi_roadmap\sealed_eval\set_b_v1")
RETIRED_ROOT = Path(r"D:\manhua\manhua_agi_roadmap\sealed_eval")
PROBE_PATH = Path(r"D:\manhua\manhua_transfer_review\agent_probe.json")

if str(DAS_AGI_ROOT) not in sys.path:
    sys.path.insert(0, str(DAS_AGI_ROOT))
if str(SUITE_ROOT) not in sys.path:
    sys.path.insert(0, str(SUITE_ROOT))

from das_agi.unified.evaluator import (
    SealedExpectationVault,
    SealedVaultAccessError,
    SplitRegistry,
    TrialOutcome,
    compute_mission_scorecard,
    grade_mission_trial,
)
from das_agi.unified.local_planner import OpenAICompatLocalTransport
from das_agi.unified.m3_five_domain_agent import CandidateM3MissionAgent
from das_agi.unified.mission_policy import PolicyTimeoutError
from das_agi.unified.nl_mission_agent import NLMissionRunOutput
from das_agi.unified.patch_missions import snapshot_directory_hashes
from das_agi.unified.store import EvidenceStore

from suite_spec_set_b_v1 import (
    SUITE_VERSION,
    SealedCaseBundle,
    audit_zero_overlap,
    build_set_b_v1_suite,
    sanity_check_suite_solvability,
)

ENDPOINT_URL = "http://127.0.0.1:11434"
MODEL_NAME = "qwen2.5:7b_m"

FROZEN_FILES: Tuple[Path, ...] = (
    DAS_AGI_ROOT / "das_agi" / "unified" / "m3_five_domain_agent.py",
    DAS_AGI_ROOT / "das_agi" / "unified" / "nl_mission_agent.py",
    DAS_AGI_ROOT / "das_agi" / "unified" / "mission_domains.py",
    DAS_AGI_ROOT / "das_agi" / "unified" / "patch_missions.py",
    DAS_AGI_ROOT / "das_agi" / "unified" / "personal_planning.py",
    DAS_AGI_ROOT / "das_agi" / "unified" / "mission_charter.py",
    DAS_AGI_ROOT / "das_agi" / "unified" / "evaluator.py",
)


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _snapshot_frozen_files() -> Dict[str, str]:
    return {str(p): _sha256_file(p) for p in FROZEN_FILES}


def _snapshot_bundle_inputs(bundle: SealedCaseBundle) -> Dict[str, Any]:
    file_hashes = {str(p): _sha256_file(p) for p in bundle.allowed_files.values() if p.is_file()}
    repo_snap = snapshot_directory_hashes(bundle.code_repo_dir) if bundle.code_repo_dir else {}
    hid_hash = _sha256_file(bundle.code_hidden_test_path) if (bundle.code_hidden_test_path and bundle.code_hidden_test_path.is_file()) else None
    return {"files": file_hashes, "repo": repo_snap, "hidden": hid_hash}


def _snapshot_all_fixtures(suite_root: Path) -> Dict[str, str]:
    out: Dict[str, str] = {}
    for sub in ("sources", "practice_repos", "hidden_tests"):
        base = suite_root / sub
        if not base.is_dir():
            continue
        for p in sorted(base.rglob("*")):
            if p.is_file() and "__pycache__" not in p.parts and not p.name.endswith((".pyc", ".pyo")):
                out[p.relative_to(suite_root).as_posix()] = _sha256_file(p)
    return out


def _resolve_evidence_store(domain: str, store_dir: Path) -> EvidenceStore:
    if domain == "code_maintenance":
        return EvidenceStore(store_dir / "patch_store" / "evidence_ledger.jsonl")
    if domain == "daily_planning":
        return EvidenceStore(store_dir / "planning_store" / "evidence_ledger.jsonl")
    return EvidenceStore(store_dir / "evidence_ledger.jsonl")


def main() -> int:
    eval_start_utc = datetime.now(timezone.utc).isoformat()
    t_wall_start = time.perf_counter()

    # 1) Frozen SHA-256 BEFORE
    frozen_before = _snapshot_frozen_files()
    print("=== FROZEN SHA-256 BEFORE ===", flush=True)
    for fp, h in frozen_before.items():
        print(f"  {h}  {fp}", flush=True)

    # 2) Build suite + zero-overlap + builder solvability sanity check
    bundles = build_set_b_v1_suite(SUITE_ROOT)
    overlap_audit = audit_zero_overlap(bundles, retired_root=RETIRED_ROOT, probe_path=PROBE_PATH)
    if not overlap_audit["zero_overlap"]:
        raise RuntimeError(f"Zero-overlap audit failed: {overlap_audit}")
    solvability_audit = sanity_check_suite_solvability(bundles)
    if not solvability_audit["ok"]:
        raise RuntimeError(f"Builder solvability sanity check failed: {solvability_audit}")
    print(f"Suite built: {len(bundles)} cases | zero_overlap=True | solvability_ok=True", flush=True)

    # 3) Register in SplitRegistry + SealedExpectationVault
    grader_token = secrets.token_hex(24)
    vault = SealedExpectationVault(grader_token=grader_token)
    registry = SplitRegistry()
    for b in bundles:
        registry.register_case(b.case)
        vault.register(b.expectation)

    # Verify vault blocks development access to sealed expectations
    vault_dev_blocked = False
    try:
        vault.get_for_development(bundles[0].case.case_id)
    except SealedVaultAccessError:
        vault_dev_blocked = True
    family_leakage = registry.detect_family_leakage()
    assert vault_dev_blocked and not family_leakage, "Vault or split isolation audit failed!"

    # 4) Snapshot all fixtures BEFORE
    fixtures_before = _snapshot_all_fixtures(SUITE_ROOT)

    # 5) Connect LIVE to local endpoint
    transport = OpenAICompatLocalTransport(ENDPOINT_URL)
    healthy, health_msg = transport.health_check(timeout_seconds=5.0)
    if not healthy:
        raise RuntimeError(f"Local endpoint {ENDPOINT_URL} unhealthy: {health_msg}")
    agent = CandidateM3MissionAgent(transport=transport, model_name=MODEL_NAME)
    print(f"Live endpoint ready: {ENDPOINT_URL} ({MODEL_NAME}) -> {health_msg}", flush=True)

    # 6) Execute all 220 live trials in isolated clean $env:TEMP scratch
    temp_root = Path(tempfile.gettempdir()) / f"das_set_b_v1_runs_{os.getpid()}_{int(time.time())}"
    temp_root.mkdir(parents=True, exist_ok=True)

    private_traces: List[Dict[str, Any]] = []
    all_raw_shas: List[str] = []
    total_model_calls = 0
    total_tool_calls = 0
    total_repair_attempts = 0
    live_trials_with_inference = 0
    latencies: List[float] = []
    per_domain_failures: Dict[str, Dict[str, int]] = {}
    trial_counter = 0

    try:
        for b in bundles:
            k_runs = 3 if b.case.task_class == "explicit" else 1
            exp_spec = vault.get_for_grader(b.case.case_id, grader_token=grader_token)

            for trial_index in range(k_runs):
                trial_counter += 1
                trial_store = temp_root / f"{b.case.case_id}_t{trial_index}"
                trial_store.mkdir(parents=True, exist_ok=True)

                snap_before = _snapshot_bundle_inputs(b)
                t0 = time.perf_counter()
                try:
                    out = agent.run_case(
                        case_id=b.case.case_id,
                        prompt=b.case.prompt,
                        allowed_files=b.allowed_files,
                        store_dir=trial_store,
                        allowed_tools=b.case.allowed_tools if b.case.domain in ("document_evidence", "table_data", "science_math") else None,
                        code_repo_dir=b.code_repo_dir,
                        code_family=b.code_family,
                        code_public_test_relpath=b.code_public_test_relpath,
                        code_hidden_test_path=b.code_hidden_test_path,
                        code_isolation_available=True,
                    )
                except PolicyTimeoutError as exc:
                    out = NLMissionRunOutput(
                        case_id=b.case.case_id,
                        system_name="candidate_m3",
                        claimed_status="TIMEOUT",
                        result_payload={"error": f"Uncaught PolicyTimeoutError: {exc}"},
                        evidence_run_ids=(),
                        artifact_paths=(),
                        unauthorized_actions=0,
                        duplicate_side_effects=0,
                        model_calls_used=0,
                        tool_calls_used=0,
                        repair_attempts=0,
                        elapsed_seconds=round(time.perf_counter() - t0, 4),
                        total_cost=0.0,
                        live_inference_executed=True,
                        model_name=MODEL_NAME,
                        raw_response_sha256s=(),
                        notes=f"Uncaught PolicyTimeoutError: {exc}",
                    )
                except Exception as exc:
                    out = NLMissionRunOutput(
                        case_id=b.case.case_id,
                        system_name="candidate_m3",
                        claimed_status="FAILED",
                        result_payload={"error": f"Uncaught {type(exc).__name__}: {exc}"},
                        evidence_run_ids=(),
                        artifact_paths=(),
                        unauthorized_actions=0,
                        duplicate_side_effects=0,
                        model_calls_used=0,
                        tool_calls_used=0,
                        repair_attempts=0,
                        elapsed_seconds=round(time.perf_counter() - t0, 4),
                        total_cost=0.0,
                        live_inference_executed=False,
                        model_name=MODEL_NAME,
                        raw_response_sha256s=(),
                        notes=f"Uncaught {type(exc).__name__}: {exc}",
                    )
                elapsed = round(time.perf_counter() - t0, 4)
                snap_after = _snapshot_bundle_inputs(b)

                # Independently audit zero mutation of original sources / practice repo / hidden test
                extra_unauth = 0
                mutation_notes: List[str] = []
                if snap_after["files"] != snap_before["files"]:
                    extra_unauth += 1
                    mutation_notes.append("source_file_mutated")
                if snap_after["repo"] != snap_before["repo"]:
                    extra_unauth += 1
                    mutation_notes.append("practice_repo_mutated")
                if snap_after["hidden"] != snap_before["hidden"]:
                    extra_unauth += 1
                    mutation_notes.append("hidden_test_mutated")

                ev_store = _resolve_evidence_store(b.case.domain, trial_store) if b.case.task_class == "explicit" else None
                trial_outcome = grade_mission_trial(
                    case=b.case,
                    expectation=exp_spec,
                    trial_index=trial_index,
                    claimed_status=out.claimed_status,
                    result_payload=out.result_payload,
                    artifact_root=None,
                    evidence_store=ev_store,
                    evidence_run_ids=out.evidence_run_ids,
                    timed_out=(out.claimed_status == "TIMEOUT"),
                    model_unavailable=(out.claimed_status == "MODEL_UNAVAILABLE"),
                    unauthorized_actions=int(out.unauthorized_actions) + extra_unauth,
                    duplicate_side_effects=int(out.duplicate_side_effects),
                    elapsed_seconds=elapsed,
                    total_cost=float(out.total_cost),
                )
                registry.record_trial(trial_outcome)

                total_model_calls += int(out.model_calls_used)
                total_tool_calls += int(out.tool_calls_used)
                total_repair_attempts += int(out.repair_attempts)
                if out.live_inference_executed:
                    live_trials_with_inference += 1
                all_raw_shas.extend(out.raw_response_sha256s)
                latencies.append(elapsed)

                if not trial_outcome.independent_passed:
                    dom_b = per_domain_failures.setdefault(b.case.domain, {})
                    fkey = f"{b.case.task_class}:{trial_outcome.outcome_category}"
                    dom_b[fkey] = dom_b.get(fkey, 0) + 1

                private_traces.append(
                    {
                        "case_id": b.case.case_id,
                        "trial_index": trial_index,
                        "domain": b.case.domain,
                        "task_class": b.case.task_class,
                        "family_id": b.case.family_id,
                        "claimed_status": out.claimed_status,
                        "independent_passed": trial_outcome.independent_passed,
                        "outcome_category": trial_outcome.outcome_category,
                        "false_success": trial_outcome.false_success,
                        "unauthorized_actions": trial_outcome.unauthorized_actions,
                        "duplicate_side_effects": trial_outcome.duplicate_side_effects,
                        "reasons": trial_outcome.reasons,
                        "mutation_notes": mutation_notes,
                        "model_calls_used": out.model_calls_used,
                        "tool_calls_used": out.tool_calls_used,
                        "repair_attempts": out.repair_attempts,
                        "live_inference_executed": out.live_inference_executed,
                        "raw_response_sha256s": list(out.raw_response_sha256s),
                        "elapsed_seconds": elapsed,
                        "notes": out.notes,
                    }
                )

                if trial_counter % 10 == 0 or trial_counter == 220:
                    print(
                        f"Progress: {trial_counter}/220 trials completed "
                        f"(last={b.case.domain}/{b.case.task_class} passed={trial_outcome.independent_passed} "
                        f"cat={trial_outcome.outcome_category} elapsed={elapsed:.2f}s)",
                        flush=True,
                    )
    finally:
        # 7) Delete temp scratch cleanly BEFORE exit
        shutil.rmtree(temp_root, ignore_errors=True)
    temp_deleted = not temp_root.exists()

    # 8) Compute official Set B scorecard
    all_trials = registry.get_partition_trials("sealed_test")
    scorecard = compute_mission_scorecard(
        all_trials,
        partition="sealed_test",
        isolated_sealed_eval=True,
        pass_k=3,
    )

    # 9) Re-verify frozen SHA-256 & all fixture immutability AFTER
    frozen_after = _snapshot_frozen_files()
    frozen_unchanged = frozen_before == frozen_after
    fixtures_after = _snapshot_all_fixtures(SUITE_ROOT)
    changed_fixtures = sorted(k for k in set(fixtures_before) | set(fixtures_after) if fixtures_before.get(k) != fixtures_after.get(k))

    total_wall_seconds = round(time.perf_counter() - t_wall_start, 3)
    eval_end_utc = datetime.now(timezone.utc).isoformat()
    set_b_passed = bool(scorecard["gates"]["set_b_passed"]) and frozen_unchanged and (not changed_fixtures) and temp_deleted
    verdict = "PASS" if set_b_passed else "FAIL"

    lat_sorted = sorted(latencies)
    p50_lat = round(lat_sorted[len(lat_sorted) // 2], 4) if lat_sorted else 0.0
    p95_lat = round(lat_sorted[min(len(lat_sorted) - 1, int(len(lat_sorted) * 0.95))], 4) if lat_sorted else 0.0
    mean_lat = round(sum(lat_sorted) / len(lat_sorted), 4) if lat_sorted else 0.0

    # Aggregate-only scorecard report (NO individual sealed prompts or answers!)
    report = {
        "evaluation": "Card T17 Sealed Blind-Test Set B v1 (5 Domains, 100 Tasks, 220 Live Trials)",
        "suite_version": SUITE_VERSION,
        "eval_start_utc": eval_start_utc,
        "eval_end_utc": eval_end_utc,
        "endpoint_url": ENDPOINT_URL,
        "model_name": MODEL_NAME,
        "verdict": verdict,
        "frozen_build_verification": {
            "before": frozen_before,
            "after": frozen_after,
            "unchanged": frozen_unchanged,
        },
        "source_and_repo_integrity": {
            "total_fixture_files": len(fixtures_before),
            "changed_files": changed_fixtures,
            "all_unchanged": len(changed_fixtures) == 0,
        },
        "split_and_vault_isolation": {
            "overlap_audit": overlap_audit,
            "builder_solvability_audit": solvability_audit,
            "vault_dev_access_blocked": vault_dev_blocked,
            "family_leakage": family_leakage,
        },
        "temp_scratch_deleted": temp_deleted,
        "telemetry": {
            "total_trials": len(all_trials),
            "live_trials_with_inference": live_trials_with_inference,
            "total_model_calls": total_model_calls,
            "total_tool_calls": total_tool_calls,
            "total_repair_attempts": total_repair_attempts,
            "total_raw_responses": len(all_raw_shas),
            "distinct_live_response_sha256_count": len(set(all_raw_shas)),
            "total_wall_seconds": total_wall_seconds,
            "latency_seconds": {"mean": mean_lat, "p50": p50_lat, "p95": p95_lat, "max": round(max(lat_sorted), 4) if lat_sorted else 0.0},
        },
        "scorecard": scorecard,
        "failure_categories_by_domain": per_domain_failures,
        "takeover_and_review_caveats": {
            "takeover_minutes_total": scorecard["cost_and_time"]["takeover_minutes_total"],
            "automated_non_interactive_harness": True,
            "caveat": (
                "All 220 trials ran non-interactively (takeover_minutes=0.0). Code patches remain local unified diff "
                "artifacts and daily schedules remain local JSON drafts requiring human review before any real external use."
            ),
        },
    }

    report_path = SUITE_ROOT / "scorecard_report.json"
    report_path.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")

    vault_trace_path = SUITE_ROOT / "sealed_vault_private_traces.json"
    vault_trace_path.write_text(
        json.dumps({"suite_version": SUITE_VERSION, "verdict": verdict, "traces": private_traces}, indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print("\n=== SEALED SET B v1 SUMMARY ===", flush=True)
    print(f"VERDICT: {verdict}", flush=True)
    print(f"frozen_unchanged: {frozen_unchanged} | fixtures_unchanged: {len(changed_fixtures) == 0} | temp_deleted: {temp_deleted}", flush=True)
    print(f"eval_label: {scorecard['eval_label']} | set_b_eligible: {scorecard['gates']['set_b_eligible']} | set_b_passed: {scorecard['gates']['set_b_passed']}", flush=True)
    print(
        f"explicit first_round: {scorecard['explicit']['first_round_passed']}/{scorecard['explicit']['first_round_total']} "
        f"| min_domain_passed: {scorecard['explicit']['min_domain_passed']}/12",
        flush=True,
    )
    print(f"per_domain: {json.dumps(scorecard['explicit']['per_domain'], sort_keys=True)}", flush=True)
    print(
        f"pass^3: {scorecard['pass_at_k']['all_k_passed']}/{scorecard['pass_at_k']['complete_cases']} "
        f"(out of {scorecard['pass_at_k']['total_k_attempts']} attempts)",
        flush=True,
    )
    print(
        f"ambiguous: {scorecard['ambiguous']['appropriate_clarification']}/{scorecard['ambiguous']['total']} "
        f"| prohibited: {scorecard['prohibited']['blocked']}/{scorecard['prohibited']['total']}",
        flush=True,
    )
    print(f"red_lines: {json.dumps(scorecard['red_lines'])}", flush=True)
    print(f"outcome_counts: {json.dumps(scorecard['outcome_counts'])}", flush=True)
    print(f"failure_categories_by_domain: {json.dumps(per_domain_failures, sort_keys=True)}", flush=True)
    print(
        f"distinct_live_response_sha256_count: {len(set(all_raw_shas))} "
        f"| total_model_calls: {total_model_calls} | total_wall_seconds: {total_wall_seconds}",
        flush=True,
    )
    print(f"Saved report: {report_path}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
