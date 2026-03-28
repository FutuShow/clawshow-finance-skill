# Install

This repository is a documentation-first starter skill.

Version `0.1.0` does not ship a runtime, OCR adapter, finance system connector, or secret-dependent setup flow. Installation for the MVP means:

1. clone the repository
2. read `skill-manifest.json`
3. review the task boundary in `README.md`
4. register the skill in a curated discovery catalog or host registry
5. use `docs/invoke.md` and `examples/` as the canonical invocation contract

## Why The Install Flow Is Minimal

The purpose of the first version is to establish a stable, reviewable skill contract before implementation expands. That keeps the starter skill:

- easy to inspect
- easy to catalog
- easy to test with sample payloads
- easy to adopt for solo builders

## Current Install Requirements

- a host or agent that can read JSON task payloads
- support for the three documented task names
- invoice or finance document text already available in input
- no environment variables required
- no accounting-system credentials required

## Deterministic Success State

Installation is considered successful when:

- the repository is available locally
- the manifest can be parsed
- the host can identify the three supported tasks
- the examples can be matched to the documented invocation shapes

## Not Included Yet

The following are intentionally out of scope for `0.1.0`:

- packaged runtime
- CLI installer
- OCR ingestion pipeline
- QuickBooks, Xero, NetSuite, or ERP integration
- payment execution
- ledger posting
- secret provisioning

When a runtime is added later, this document should expand with exact host setup steps and compatibility notes.

