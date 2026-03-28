# ClawShow Finance Starter Skill

`clawshow-finance-skill` is a narrow reference starter skill for a small set of finance document assistance tasks:

- `classify_invoice`
- `extract_finance_fields`
- `generate_followup_summary`

It is intentionally not a full finance platform, not an ERP, not an accounting system, and not a document ingestion pipeline. The goal is to provide one simple, AI-friendly finance skill that is easy to discover, easy to install, easy to invoke, easy to verify, and easy to select correctly.

## What This Skill Does

This repository defines a documentation-first starter skill contract for AI hosts that need lightweight finance document help without taking on bookkeeping infrastructure or multi-system workflow complexity.

The first version focuses on three tasks only:

1. `classify_invoice`
2. `extract_finance_fields`
3. `generate_followup_summary`

Each task takes structured input, produces a narrow output shape, and avoids side effects such as posting to accounting software, changing payment state, creating ledger entries, or sending messages automatically.

## Task Boundary

This skill covers:

- understanding one invoice or finance-related document at a time
- assigning a lightweight document classification
- extracting a small set of structured finance fields
- generating a short follow-up summary for a human operator

This skill does not cover:

- ERP workflows
- accounts payable automation
- payments execution
- ledger posting
- reconciliation
- tax calculation
- OCR pipeline management
- accounting policy decisions
- vendor master data management
- approval routing systems
- full document management systems

That narrow boundary is deliberate. A starter skill should be small enough for hosts, AI agents, and solo founders to understand quickly and verify with minimal setup.

## Why It Is Intentionally Narrow

ClawShow discovery works better when skills are curated, scoped, and legible. A narrow skill is:

- easier to classify in a curated discovery layer
- easier to install because it has fewer moving parts
- easier to invoke because task names are explicit
- easier to verify because the expected behavior is predictable
- easier to select because prerequisites and blockers are obvious

This repository is meant to be a clean reference artifact, not a mini finance product.

## Fit Within The ClawShow Discovery Layer

This skill is designed to follow the discovery-layer starter rules:

- curated discovery first: the manifest is explicit and reviewable
- OpenClaw-compatible first: the task surface is small, declarative, and host-friendly
- documentation-first: install, invoke, and verify flows are readable before any runtime exists

The repository gives discovery systems enough metadata to index the skill and gives AI hosts enough structure to decide whether this skill should be selected.

## Repository Layout

- `README.md`: overview, boundary, and discovery-layer fit
- `skill-manifest.json`: machine-readable discovery metadata
- `.env.example`: placeholder configuration notes
- `docs/install.md`: install expectations for the starter version
- `docs/invoke.md`: invocation contract and examples
- `docs/verify.md`: simple verification flow
- `docs/selection-guidelines.md`: AI selection rules and blockers
- `examples/example-1.json`: invoice classification example
- `examples/example-2.json`: finance field extraction example

## MVP Status

This is a first documentation-first version. It defines the starter contract, task boundary, selection rules, and verification flow. It does not yet include a runtime implementation, OCR engine, finance system connectors, or production delivery mechanisms.
