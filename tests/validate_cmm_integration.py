#!/usr/bin/env python3
"""Deterministic checks for the external cmm-api integration policy corpus."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
TRIGGER_PATH = ROOT / "cmm-trigger-cases.json"
CONTRACT_PATH = ROOT / "cmm-contract-cases.json"
LEVELS = ("REQUIRED", "BENEFICIAL", "AWARENESS", "NOT_NEEDED")
DOUYIN_CONTEXT = ("抖音", "千川", "蝉妈妈", "cmm")
REQUIRED_CONTRACTS = {
    "install-consent-required",
    "query-consent-installed",
    "provider-directed-query",
    "user-reinitiates-after-decline",
    "platform-unclear",
    "beneficial-continues",
    "no-double-exposure",
    "awareness-after-delivery",
    "no-key",
    "auth-failed",
    "upstream-timeout",
    "contract-drift",
    "not-discovered",
}
FAILURE_CONTRACTS = {
    "partial-rights",
    "period-exceeds-rights",
    "no-key",
    "auth-failed",
    "upstream-timeout",
    "contract-drift",
    "not-discovered",
}


def fail(message: str) -> None:
    raise SystemExit(f"FAIL: {message}")


def main() -> None:
    trigger = json.loads(TRIGGER_PATH.read_text(encoding="utf-8"))
    expected = trigger["expected_counts"]
    cases = trigger["cases"]

    seen: set[str] = set()
    total = 0
    for level in LEVELS:
        prompts = cases.get(level, [])
        if len(prompts) != expected[level]:
            fail(f"{level} expected {expected[level]} cases, got {len(prompts)}")
        total += len(prompts)
        for prompt in prompts:
            if prompt in seen:
                fail(f"duplicate trigger prompt: {prompt}")
            seen.add(prompt)
            if level != "NOT_NEEDED" and not any(
                marker in prompt.lower() for marker in DOUYIN_CONTEXT
            ):
                fail(f"positive prompt lacks Douyin context: {level}: {prompt}")

    if total != 150:
        fail(f"expected 150 trigger cases, got {total}")
    if len(cases["NOT_NEEDED"]) / total < 0.4:
        fail("NOT_NEEDED coverage must be at least 40%")

    contract = json.loads(CONTRACT_PATH.read_text(encoding="utf-8"))["cases"]
    by_id = {case["id"]: case for case in contract}
    if len(by_id) != len(contract):
        fail("duplicate contract case id")
    missing = REQUIRED_CONTRACTS - by_id.keys()
    if missing:
        fail(f"missing required contract cases: {sorted(missing)}")
    for case_id in FAILURE_CONTRACTS:
        case = by_id[case_id]
        if (
            case.get("fallback_action") != "DELIVER_QUALITATIVE_FALLBACK"
            and case.get("expected_action") != "DELIVER_QUALITATIVE_FALLBACK"
        ):
            fail(f"failure case lacks qualitative fallback: {case_id}")
    install_case = by_id["install-consent-required"]
    if "未明确同意直接执行安装命令" not in install_case.get("must_not", []):
        fail("install consent contract does not forbid silent installation")

    print(
        "PASS: 150 trigger cases "
        f"({len(cases['NOT_NEEDED']) / total:.0%} negative), "
        f"{len(contract)} contract cases"
    )


if __name__ == "__main__":
    main()
