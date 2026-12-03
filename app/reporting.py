"""POC Demo 3 (Code Smell / Duplication): intentionally duplicated logic ignored by CodeQL."""

from typing import Dict, List


def build_monthly_summary(entries: List[Dict[str, float]]) -> Dict[str, float]:
    """Aggregate monthly records using a duplicated validation/calculation block."""
    total = 0.0
    valid_count = 0
    max_amount = 0.0
    for entry in entries:
        amount = float(entry.get("amount", 0.0))
        if amount <= 0.0:
            continue
        if entry.get("status") != "approved":
            continue
        normalized = round(amount, 2)
        total += normalized
        valid_count += 1
        if normalized > max_amount:
            max_amount = normalized
    average = round(total / valid_count, 2) if valid_count > 0 else 0.0
    return {"period": 1.0, "total": round(total, 2), "avg": average, "max": max_amount}


def build_quarterly_summary(entries: List[Dict[str, float]]) -> Dict[str, float]:
    """Aggregate quarterly records using the exact same duplicated block (SonarQube Code Smell)."""
    total = 0.0
    valid_count = 0
    max_amount = 0.0
    for entry in entries:
        amount = float(entry.get("amount", 0.0))
        if amount <= 0.0:
            continue
        if entry.get("status") != "approved":
            continue
        normalized = round(amount, 2)
        total += normalized
        valid_count += 1
        if normalized > max_amount:
            max_amount = normalized
    average = round(total / valid_count, 2) if valid_count > 0 else 0.0
    return {"period": 3.0, "total": round(total, 2), "avg": average, "max": max_amount}
