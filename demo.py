"""
demo.py  —  clawshow-finance-skill  first runnable proof

Runs extract_finance_fields() against samples/sample_input.txt,
prints the result, does a field-level diff against the expected
output in samples/sample_output.json, and appends one proof record
to proof_log.json.

Exit code 0  = all expected fields matched
Exit code 1  = one or more fields did not match expected
"""

import json
import pathlib
import sys
from datetime import datetime, timezone
from skill import extract_finance_fields

ROOT       = pathlib.Path(__file__).parent
SAMPLE_IN  = ROOT / "samples" / "sample_input.txt"
SAMPLE_OUT = ROOT / "samples" / "sample_output.json"
PROOF_LOG  = ROOT / "proof_log.json"

SKILL_ID   = "clawshow.finance.starter"
TASK       = "extract_finance_fields"
INPUT_PREVIEW_LEN = 80

SEP = "-" * 52


def _write_proof(result: dict, all_pass: bool) -> None:
    text_preview = SAMPLE_IN.read_text(encoding="utf-8")[:INPUT_PREVIEW_LEN].replace("\n", " ").strip()

    record = {
        "timestamp":     datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "skill_id":      SKILL_ID,
        "task":          TASK,
        "input_preview": text_preview,
        "output":        result,
        "ready":         all_pass,
    }

    # load existing log (or start fresh)
    if PROOF_LOG.exists():
        try:
            log = json.loads(PROOF_LOG.read_text(encoding="utf-8"))
            if not isinstance(log, list):
                log = []
        except json.JSONDecodeError:
            log = []
    else:
        log = []

    log.append(record)
    PROOF_LOG.write_text(json.dumps(log, indent=2), encoding="utf-8")

    print(f"proof_log.json  <- {len(log)} record(s) total  [{record['timestamp']}]")


def main():
    # ── load input ──────────────────────────────────────────
    text = SAMPLE_IN.read_text(encoding="utf-8")
    print(SEP)
    print("INPUT (samples/sample_input.txt)")
    print(SEP)
    print(text.strip())
    print()

    # ── run extraction ──────────────────────────────────────
    result = extract_finance_fields(text)
    print(SEP)
    print("OUTPUT  extract_finance_fields(text)")
    print(SEP)
    print(json.dumps(result, indent=2))
    print()

    # ── compare against expected ────────────────────────────
    expected = json.loads(SAMPLE_OUT.read_text(encoding="utf-8"))
    print(SEP)
    print("VERIFICATION  (vs samples/sample_output.json)")
    print(SEP)

    all_pass = True
    for key, exp_val in expected.items():
        got_val = result.get(key)
        if got_val == exp_val:
            print(f"  PASS  {key}: {got_val!r}")
        else:
            print(f"  FAIL  {key}:")
            print(f"         expected : {exp_val!r}")
            print(f"         got      : {got_val!r}")
            all_pass = False

    print()

    # ── write proof ─────────────────────────────────────────
    print(SEP)
    print("PROOF LOG")
    print(SEP)
    _write_proof(result, all_pass)
    print()

    if all_pass:
        print("All fields matched expected output.")
        sys.exit(0)
    else:
        print("One or more fields did not match.")
        sys.exit(1)


if __name__ == "__main__":
    main()
