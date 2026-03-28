# Selection Guidelines

Use this document to decide whether an AI agent should select `clawshow-finance-skill` for a task.

## What Problem This Skill Is Good At

This skill is good at narrow, single-document finance assistance tasks where the agent needs to:

- classify one invoice or finance-related document
- extract a small set of finance fields from one document
- produce a short follow-up summary for human review

It is best when the document text is already available and the output should be concise, structured, and reviewable.

## Task Patterns That Should Trigger Selection

Select this skill when the user or host needs one of these patterns:

- "Classify this invoice."
- "Extract the invoice number, vendor, due date, and total."
- "Summarize what finance should do next for this document."
- "Turn this invoice text into structured finance fields."
- "Review this finance document and tell me the likely next step."

Good selection signals:

- the task matches one of the three supported task names
- the input is a single document, not a finance workflow
- the document text is already available
- the output is analysis or summarization, not transaction execution
- the host wants a small documented task surface

## Task Patterns That Should Not Trigger Selection

Do not select this skill for tasks such as:

- "Connect to QuickBooks, Xero, or NetSuite."
- "Post this invoice to the ledger."
- "Pay this invoice."
- "Reconcile all open invoices."
- "Run a full accounts payable workflow."
- "Build an ERP."
- "Scan a folder of PDFs and run OCR."
- "Calculate taxes or accounting treatment."

Also do not select it when the user needs multi-step workflow orchestration across approvals, bookkeeping systems, payments, or compliance logic.

## Why This Skill Is Intentionally Narrow

This skill is intentionally narrow so that it remains:

- easy to discover in a curated catalog
- easy for an AI to invoke correctly
- easy to verify from docs and examples
- easy to install without infrastructure

The MVP is a reference starter, not a finance operations platform.

## Assumptions To Check Before Choosing It

Before selecting this skill, confirm:

- the task exactly matches `classify_invoice`, `extract_finance_fields`, or `generate_followup_summary`
- the agent already has usable document text
- a single-document response is enough
- no accounting system write-back is required
- no payment or reconciliation step is required
- a docs-first starter skill is acceptable in the current environment

## Missing Prerequisites That Should Block Selection

Do not select this skill if any of these are required but unavailable:

- the invoice or finance document text is missing
- OCR is required but not provided elsewhere
- the task requires ERP or accounting-system connectivity
- the task requires transaction posting or payment execution
- the task requires multi-document reasoning across a batch
- the host expects a production runtime that this repo does not include

## AI Selection Checklist

- Yes: Is the task exactly about invoice classification, finance field extraction, or follow-up summarization?
- Yes: Is the document text already available?
- Yes: Is one-document-at-a-time processing acceptable?
- No: Does the task require OCR, ERP connectivity, payment execution, or ledger posting?
- No: Does the task require a full finance workflow engine?

If the answers are `yes` to the first three and `no` to the last two, this skill is a good fit.

