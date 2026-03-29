"""
clawshow-finance-skill  —  extract_finance_fields
First runnable proof: pure stdlib, no external deps.
"""

import re
import json
from datetime import datetime
from typing import Optional


# ── currency symbols / codes we recognise ──────────────────────────────────
_CURRENCY_MAP = {
    "$": "USD", "£": "GBP", "€": "EUR", "¥": "JPY",
    "USD": "USD", "GBP": "GBP", "EUR": "EUR", "JPY": "JPY",
    "CAD": "CAD", "AUD": "AUD", "CNY": "CNY", "HKD": "HKD",
}

# ── category keywords ───────────────────────────────────────────────────────
_CATEGORY_KEYWORDS = {
    "software":   ["software", "license", "subscription", "saas", "cloud", "api"],
    "utilities":  ["electricity", "water", "gas", "internet", "broadband", "utility"],
    "travel":     ["flight", "hotel", "accommodation", "airline", "transport", "uber", "taxi"],
    "office":     ["office", "stationery", "furniture", "supplies", "equipment"],
    "services":   ["consulting", "service", "support", "maintenance", "professional"],
    "marketing":  ["advertising", "marketing", "seo", "social media", "promotion"],
    "food":       ["restaurant", "catering", "food", "meal", "lunch", "dinner"],
}

# ── month name → number ─────────────────────────────────────────────────────
_MONTH_NAMES = {
    "january": 1, "february": 2, "march": 3, "april": 4,
    "may": 5, "june": 6, "july": 7, "august": 8,
    "september": 9, "october": 10, "november": 11, "december": 12,
    "jan": 1, "feb": 2, "mar": 3, "apr": 4,
    "jun": 6, "jul": 7, "aug": 8, "sep": 9, "oct": 10, "nov": 11, "dec": 12,
}


def _extract_vendor(text: str) -> Optional[str]:
    """
    Look for common vendor-line patterns.
    Falls back to the first non-empty line that looks like a company name.
    """
    patterns = [
        r"(?:from|vendor|supplier|billed?\s+by|issued?\s+by)[:\s]+([A-Za-z0-9 ,\.&'\-]+)",
        r"^Invoice\s+from\s+(.+)$",
        r"^(?:bill|receipt)\s+from\s+(.+)$",
    ]
    for pat in patterns:
        m = re.search(pat, text, re.IGNORECASE | re.MULTILINE)
        if m:
            return m.group(1).strip().rstrip(".,")

    # heuristic: first line that looks like a proper-noun company name
    for line in text.splitlines():
        line = line.strip()
        if (
            2 < len(line) < 60
            and not re.match(r"^(invoice|bill|receipt|date|due|total|amount|tax)", line, re.I)
            and re.search(r"[A-Z]", line)
        ):
            return line
    return None


def _extract_amount_and_currency(text: str):
    """
    Return (amount: float, currency: str) for the largest monetary value found,
    preferring lines that contain 'total' or 'due'.
    """
    # pattern: optional currency symbol/code, digits with optional , separators, optional decimal
    money_pat = re.compile(
        r"(USD|GBP|EUR|JPY|CAD|AUD|CNY|HKD)?\s*"
        r"([\$£€¥])?\s*"
        r"([\d]{1,3}(?:,\d{3})*(?:\.\d{1,2})?)"
        r"(?:\s*(USD|GBP|EUR|JPY|CAD|AUD|CNY|HKD))?",
        re.IGNORECASE,
    )

    candidates = []  # (amount_float, currency_str, is_total_line)
    for line in text.splitlines():
        is_total = bool(re.search(r"\b(total|amount due|balance due|due)\b", line, re.I))
        for m in money_pat.finditer(line):
            pre_code, symbol, digits, post_code = m.groups()
            raw = digits.replace(",", "")
            try:
                amount = float(raw)
            except ValueError:
                continue
            if amount == 0:
                continue

            # resolve currency
            code = (pre_code or post_code or "").upper()
            if not code and symbol:
                code = _CURRENCY_MAP.get(symbol, "USD")
            if not code:
                code = "USD"  # default assumption

            candidates.append((amount, code, is_total))

    if not candidates:
        return None, "USD"

    # prefer total-line hits; among those take the largest
    total_hits = [(a, c) for a, c, t in candidates if t]
    if total_hits:
        amount, currency = max(total_hits, key=lambda x: x[0])
    else:
        amount, currency = max(candidates, key=lambda x: x[0])[:2]

    return amount, currency


def _extract_due_date(text: str) -> Optional[str]:
    """
    Return ISO-8601 date string (YYYY-MM-DD) for the due date.
    Looks for 'due date', 'payment due', 'due by', 'pay by', etc.
    """
    # Priority: lines explicitly mentioning due / payment date
    due_line_pat = re.compile(
        r"(?:due\s+date|payment\s+due|due\s+by|pay\s+by|remit\s+by|due)[:\s]+(.{5,30})",
        re.IGNORECASE,
    )

    date_patterns = [
        # YYYY-MM-DD
        (r"(\d{4})-(\d{2})-(\d{2})", lambda m: (int(m[0]), int(m[1]), int(m[2]))),
        # MM/DD/YYYY — treat first field as month
        (r"(\d{1,2})/(\d{1,2})/(\d{4})", lambda m: (int(m[2]), int(m[0]), int(m[1]))),
        # Month DD, YYYY
        (
            r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})",
            lambda m: (int(m[2]), _MONTH_NAMES.get(m[0].lower()), int(m[1])),
        ),
        # DD Month YYYY
        (
            r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})",
            lambda m: (int(m[2]), _MONTH_NAMES.get(m[1].lower()), int(m[0])),
        ),
    ]

    def parse_date(snippet: str) -> Optional[str]:
        for pat, extractor in date_patterns:
            m = re.search(pat, snippet)
            if m:
                try:
                    y, mo, d = extractor(m.groups())
                    if mo and 1 <= mo <= 12 and 1 <= d <= 31:
                        return f"{y:04d}-{mo:02d}-{d:02d}"
                except (TypeError, ValueError):
                    pass
        return None

    # First pass: lines with explicit due keywords
    for line in text.splitlines():
        m = due_line_pat.search(line)
        if m:
            result = parse_date(m.group(1))
            if result:
                return result
            # the date might be on the same line but after the keyword match
            result = parse_date(line)
            if result:
                return result

    # Second pass: any date on lines containing "due"
    for line in text.splitlines():
        if re.search(r"\bdue\b", line, re.I):
            result = parse_date(line)
            if result:
                return result

    return None


def _guess_category(text: str) -> str:
    text_lower = text.lower()
    scores = {cat: 0 for cat in _CATEGORY_KEYWORDS}
    for cat, keywords in _CATEGORY_KEYWORDS.items():
        for kw in keywords:
            if kw in text_lower:
                scores[cat] += 1
    best = max(scores, key=lambda c: scores[c])
    return best if scores[best] > 0 else "other"


# ── public API ──────────────────────────────────────────────────────────────

def extract_finance_fields(text: str) -> dict:
    """
    Extract structured finance fields from free-form invoice / receipt text.

    Returns:
        {
            "vendor":        str | None,
            "amount":        float | None,
            "currency":      str,          # ISO-4217 code, defaults to "USD"
            "due_date":      str | None,   # YYYY-MM-DD or None
            "category_guess": str,         # best-effort category label
        }
    """
    vendor = _extract_vendor(text)
    amount, currency = _extract_amount_and_currency(text)
    due_date = _extract_due_date(text)
    category = _guess_category(text)

    return {
        "vendor": vendor,
        "amount": amount,
        "currency": currency,
        "due_date": due_date,
        "category_guess": category,
    }


if __name__ == "__main__":
    import sys
    raw = sys.stdin.read() if not sys.stdin.isatty() else ""
    if not raw:
        print("Usage: echo '<invoice text>' | python skill.py", file=sys.stderr)
        sys.exit(1)
    result = extract_finance_fields(raw)
    print(json.dumps(result, indent=2))
