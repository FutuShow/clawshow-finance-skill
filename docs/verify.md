# Verify

The starter skill is ready when an AI host or reviewer can confirm that the repository is discoverable, understandable, invokable, and selectable without guessing.

## Simple Verification Flow

1. Open `skill-manifest.json`.
2. Confirm the declared tasks are exactly:
   - `classify_invoice`
   - `extract_finance_fields`
   - `generate_followup_summary`
3. Confirm `host_compatibility` explicitly includes OpenClaw compatibility information.
4. Confirm `required_secrets` is empty for this version.
5. Confirm the install flow in `docs/install.md` does not claim a runtime that does not exist.
6. Confirm the invocation contract in `docs/invoke.md` defines input and output shapes for each task.
7. Confirm the examples in `examples/` use documented task names and structured payloads.
8. Confirm `docs/selection-guidelines.md` makes the selection boundary and blockers explicit.
9. Confirm the README states that this is not a full finance ERP or accounting platform.

## AI-Friendly Ready Check

An AI can consider this skill ready for starter-catalog inclusion if it can answer these questions with direct evidence from the repo:

- What does the skill do?
- What does it not do?
- Which tasks are supported?
- How should a host invoke each task?
- Are any secrets required?
- Is OpenClaw compatibility declared?
- Is the current version docs-only or runtime-backed?
- What conditions should block selection?

If those answers are unambiguous from the repository contents, the starter skill is ready for first-pass discovery and catalog review.

## What Verification Does Not Mean Yet

Verification in `0.1.0` does not prove:

- OCR accuracy
- production reliability
- accounting integration
- payment workflow support
- reconciliation correctness
- tax handling correctness

It only proves that the starter skill contract is documented clearly enough for discovery, installation review, invocation testing, and basic AI selection.

