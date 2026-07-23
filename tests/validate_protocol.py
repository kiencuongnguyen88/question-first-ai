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
SKILL = ROOT / "skills" / "question-first-ai" / "SKILL.md"

EXPECTED_FILES = {
    ".github/workflows/validate.yml",
    "LICENSE",
    "README.md",
    "protocol/FIVE_METRIC_CONTRACT_v0_1_1.md",
    "protocol/QUESTION_FIRST_AI_DUAL_LENS_COMPILE_FIT_v0_1_1.md",
    "tests/validate_protocol.py",
    "skills/question-first-ai/SKILL.md",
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
skill = read(SKILL)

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


# Agent Skill adapter checks.
frontmatter_match = re.match(r"\A---\n(.*?)\n---\n", skill, re.DOTALL)
check("skill_frontmatter_present", frontmatter_match is not None)
frontmatter = frontmatter_match.group(1) if frontmatter_match else ""

name_match = re.search(r"^name:\s*([a-z0-9-]+)\s*$", frontmatter, re.MULTILINE)
description_match = re.search(
    r"^description:\s*>-\s*\n(?P<body>(?:^[ \t]+.*\n?)+)",
    frontmatter,
    re.MULTILINE,
)
license_match = re.search(r"^license:\s*(.+?)\s*$", frontmatter, re.MULTILINE)

skill_name = name_match.group(1) if name_match else ""
description = ""
if description_match:
    description = " ".join(
        line.strip() for line in description_match.group("body").splitlines()
    ).strip()

check("skill_name_present", bool(skill_name))
check("skill_name_matches_directory", skill_name == SKILL.parent.name)
check("skill_name_format", re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_name or "") is not None)
check("skill_name_length", 1 <= len(skill_name) <= 64)
check("skill_description_present", bool(description))
check("skill_description_length", 1 <= len(description) <= 1024, f"length={len(description)}")
for phrase in [
    "Use this skill",
    "preserve the user's exact question",
    "resist agreement bias",
    "strongest material counterforce",
    "Do not trigger",
]:
    check(f"skill_description_required:{phrase}", phrase in description)
check("skill_license_MIT", bool(license_match and license_match.group(1).strip() == "MIT"))
for metadata_line in [
    'author: "kiencuongnguyen88"',
    'version: "0.1.1"',
    'source-repository: "kiencuongnguyen88/question-first-ai"',
    'source-protocol: "Question-First AI Dual Lens + Compile Fit v0.1.1"',
]:
    check(f"skill_metadata_required:{metadata_line}", metadata_line in frontmatter)

skill_body = skill[frontmatter_match.end():] if frontmatter_match else ""
check("skill_body_under_500_lines", len(skill_body.splitlines()) < 500)
for phrase in [
    "Treat the user's stated question and explicit constraints as primary.",
    "likely desired outcome as a hypothesis, not a fact",
    "Hold the evidence constant and reverse the user's stated conclusion",
    "Primary Value / Fit Lens",
    "Strongest Material Counterforce / Failure Lens",
    "give weak and strong evidence equal weight",
    "Do not escape into neutral synthesis",
    "Return the smallest answer that preserves decision force",
    "Do not expose private chain-of-thought",
    "AUTOMATIC_DEBATE",
]:
    check(f"skill_body_required:{phrase}", phrase in skill_body)

for forbidden in [
    "source_apply: true",
    "DB_write: true",
    "production_ready: true",
    "allowed-tools:",
]:
    check(f"skill_forbidden_absent:{forbidden}", forbidden not in skill)

for internal_term in ["DRC16", "DRC17", "RLDB", "LBS", "BAR boundary", "BFL"]:
    check(f"skill_internal_runtime_term_absent:{internal_term}", internal_term not in skill)

check(
    "readme_skill_link",
    "skills/question-first-ai/SKILL.md" in readme and SKILL.exists(),
)
check(
    "readme_skill_preview_command",
    "gh skill preview kiencuongnguyen88/question-first-ai question-first-ai" in readme,
)
check(
    "readme_skill_install_command",
    "gh skill install kiencuongnguyen88/question-first-ai question-first-ai" in readme,
)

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
