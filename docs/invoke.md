# Invoke

This starter skill exposes three MVP tasks only:

- `classify_invoice`
- `extract_finance_fields`
- `generate_followup_summary`

Each invocation should use a single task name and pass structured JSON input. Hosts should prefer explicit contracts over free-form prompts where possible.

## Task: classify_invoice

Purpose: assign a lightweight label to one invoice or finance-related document so an AI host can route it predictably.

Recommended input shape:

```json
{
  "task": "classify_invoice",
  "input": {
    "document_text": "string",
    "source_type": "invoice | receipt | quote | statement | other",
    "allowed_labels": [
      "vendor_invoice",
      "customer_invoice",
      "receipt",
      "credit_note",
      "statement",
      "other"
    ]
  }
}
```

Expected output shape:

```json
{
  "label": "string",
  "confidence": "low | medium | high",
  "reason": "string"
}
```

## Task: extract_finance_fields

Purpose: extract a small, predictable field set from one finance document.

Recommended input shape:

```json
{
  "task": "extract_finance_fields",
  "input": {
    "document_text": "string",
    "fields_requested": [
      "invoice_number",
      "vendor_name",
      "invoice_date",
      "due_date",
      "currency",
      "total_amount"
    ]
  }
}
```

Expected output shape:

```json
{
  "fields": {
    "invoice_number": "string | null",
    "vendor_name": "string | null",
    "invoice_date": "string | null",
    "due_date": "string | null",
    "currency": "string | null",
    "total_amount": "string | null"
  },
  "missing_fields": ["string"],
  "notes": ["string"]
}
```

## Task: generate_followup_summary

Purpose: produce a short human-readable summary of what needs attention after reviewing one finance document.

Recommended input shape:

```json
{
  "task": "generate_followup_summary",
  "input": {
    "document_text": "string",
    "extracted_fields": {
      "invoice_number": "string",
      "vendor_name": "string",
      "due_date": "string",
      "total_amount": "string"
    },
    "context_notes": ["string"]
  }
}
```

Expected output shape:

```json
{
  "summary": "string",
  "followup_actions": ["string"],
  "risk_flags": ["string"]
}
```

## Invocation Principles

- process one document at a time
- do not assume access to an accounting system
- do not execute payments
- do not create ledger entries
- do not require secrets for the starter version
- keep outputs concise and reviewable

## Examples

- `examples/example-1.json`: invoice classification invocation
- `examples/example-2.json`: finance field extraction invocation

