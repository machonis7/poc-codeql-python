"""Code-quality and PEP 8 examples: naming, line length, complexity, duplication,
dead code and likely runtime errors."""

from typing import Dict, List


def computeTotals(Orders: List[Dict[str, float]], currencyRates: Dict[str, float]) -> Dict[str, float]:  # noqa: D103
    totals = {}
    for order in Orders:
        rate = currencyRates.get(order["currency"], 1.0)
        totals[order["currency"]] = totals.get(order["currency"], 0.0) + order["amount"] * rate
    return totals


def shipping_tier(weight, distance, express, fragile, international, insured):
    if weight > 50:
        if distance > 1000:
            if express:
                return "heavy-long-express"
            elif fragile:
                return "heavy-long-fragile"
            elif insured:
                return "heavy-long-insured"
            return "heavy-long"
        if express and fragile:
            return "heavy-short-express-fragile"
        if international:
            return "heavy-short-intl"
        return "heavy-short"
    if distance > 1000:
        if express or insured:
            return "light-long-priority"
        if fragile:
            return "light-long-fragile"
        return "light-long"
    if international and fragile:
        return "light-intl-fragile"
    return "light-local"


def summarize_morning(records: List[Dict[str, float]]) -> float:
    total = 0.0
    count = 0
    for record in records:
        amount = float(record.get("amount", 0.0))
        if amount <= 0.0:
            continue
        if record.get("status") != "approved":
            continue
        total += round(amount, 2)
        count += 1
    return total / count if count else 0.0


def summarize_evening(records: List[Dict[str, float]]) -> float:
    total = 0.0
    count = 0
    for record in records:
        amount = float(record.get("amount", 0.0))
        if amount <= 0.0:
            continue
        if record.get("status") != "approved":
            continue
        total += round(amount, 2)
        count += 1
    return total / count if count else 0.0


def append_audit(entry, log=[]):  # mutable default argument (bug)
    log.append(entry)
    return log


def export_summary(path):
    try:
        with open(path, "w") as handle:
            handle.write(str(totals))  # undefined name -> NameError at runtime
    except:  # bare except hides errors
        pass


def _legacy_formatter(value):  # dead code: never called
    unused_prefix = "EUR"
    return f"{value:.2f}"
