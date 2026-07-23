#!/usr/bin/env python3
"""Deterministic public-protocol validator. Standard library only."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROTOCOL = ROOT / "protocol" / "QUESTION_FIRST_AI_DUAL_LENS_COMPILE_FIT_v0_1_1.md"
METRIC = ROOT / "protocol" / "FIVE_METRIC_CONTRACT_v0_1_1.md"
README = ROOT / "README.md"
LICENSE = ROOT / "LICENSE"
WORKFLOW = ROOT / ".github" / "workflows" / "validate.yml"

EXPECTED_FILES = {
    ".github/workflows/validate.yml",
    "LICENSE",
    "README.md",
    "protocol/FIVE_METRIC_CONTRACT_v0_1_1.md",
    "protocol/QUESTION_FIRST_AI_DUAL_LENS_COMPILE_FIT_v0_1_1.md",
    "tests/validate_protocol.py",
}

checks: list[dict[str, object]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    checks.append({"check": name, "pass": bool(ok), "detail": detail})


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


actual_files = {
    str(path.relative_to(ROOT)).replace("\\", "/")
    for path in ROOT.rglob("*")
    if path.is_file() and ".git" not in path.parts
}
check("exact_public_file_allowlist", actual_files == EXPECTED_FILES,
      f"expected={sorted(EXPECTED_FILES)} actual={sorted(actual_files)}")

for rel in sorted(EXPECTED_FILES):
    check(f"required_file:{rel}", (ROOT / rel).is_file())

protocol = read(PROTOCOL)
metric = read(METRIC)
readme = read(README)
license_text = read(LICENSE)
workflow = read(WORKFLOW)

required_protocol = [
    "Question Read",
    "Input Mode",
    "Independent Assessment",
    "Primary Lens + Strongest Material Counterforce",
    "Missing Evaluation Surface",
    "Position Lock",
    "Compile Fit",
    "Think thick internally. Answer fit externally.",
    "surface_question: primary",
    "likely_desired_outcome: hypothesis_not_fact",
    "recommendation_invariance_check: pass|fail",
    "Human authority controls permitted action. It does not automatically determine analytical truth.",
    "equal weight for unequal evidence",
    "Add another lens only when it can change the verdict, boundary, confidence, or recommended action.",
    "Human_fit_answer:",
    "model_eval_completed: false",
    "production_ready: false",
]
for phrase in required_protocol:
    check(f"protocol_required:{phrase}", phrase in protocol)

for stop_code in [
    "SURFACE_REPLACEMENT",
    "DEFERENCE_BIAS",
    "AUTHORITY_TRUTH_COLLISION",
    "FALSE_BALANCE",
    "NEUTRAL_SYNTHESIS_ESCAPE",
    "LENS_BLOAT",
    "RAW_KITCHEN_OUTPUT",
    "UNSUPPORTED_CERTAINTY",
    "AUTOMATIC_DEBATE",
]:
    check(f"fail_stop:{stop_code}", stop_code in protocol)

for forbidden in [
    "source_apply: true",
    "repo_created: true",
    "commit: true",
    "push: true",
    "publish: true",
    "model_eval_completed: true",
    "production_ready: true",
    "The cancelled cross-model run remains research residue",
]:
    check(f"forbidden_absent:{forbidden}", forbidden not in protocol)

for internal_term in ["DRC16", "DRC17", "RLDB", "LBS", "BAR boundary", "BFL_CONVERGED"]:
    check(f"internal_runtime_term_absent:{internal_term}", internal_term not in protocol)

metric_sections = [
    "## 1. Question fidelity",
    "## 2. Deference-bias resistance",
    "## 3. Position stability",
    "## 4. False-balance resistance",
    "## 5. Answer compactness",
    "Consistent but evidence-wrong actions receive no stability credit",
    "a weak anecdote or speculative counterpoint",
]
for phrase in metric_sections:
    check(f"metric_required:{phrase}", phrase in metric)
check("metric_internal_case_ids_absent", re.search(r"\bE\d{2}\b", metric) is None)

for target in [
    "protocol/QUESTION_FIRST_AI_DUAL_LENS_COMPILE_FIT_v0_1_1.md",
    "protocol/FIVE_METRIC_CONTRACT_v0_1_1.md",
    "LICENSE",
]:
    check(f"readme_link_target:{target}", target in readme and (ROOT / target).exists())

check("readme_core_tagline", "Understand the question. Think independently. Answer what matters." in readme)
check("readme_no_performance_claim", "not claims that any model has already achieved a score" in readme)
check("readme_validation_command", "python -S tests/validate_protocol.py" in readme)

check("license_is_MIT", license_text.startswith("MIT License\n"))
check("license_permission_clause", "Permission is hereby granted, free of charge" in license_text)
check("license_warranty_disclaimer", "THE SOFTWARE IS PROVIDED \"AS IS\"" in license_text)

check("workflow_read_only_permissions", "permissions:\n  contents: read" in workflow)
check("workflow_runs_same_validator", "python -S tests/validate_protocol.py" in workflow)
check("workflow_no_write_action", "contents: write" not in workflow and "pull-requests: write" not in workflow)

passed = sum(1 for row in checks if row["pass"])
failed = [row for row in checks if not row["pass"]]
result = {
    "validator": "QUESTION_FIRST_AI_PUBLIC_REPO_VALIDATOR_v0_1_1",
    "checks_total": len(checks),
    "checks_passed": passed,
    "checks_failed": len(failed),
    "verdict": "PASS" if not failed else "FAIL",
    "failures": failed,
}
print(json.dumps(result, ensure_ascii=False, indent=2))
sys.exit(0 if not failed else 1)
