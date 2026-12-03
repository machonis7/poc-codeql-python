"""Utility helpers for tier discounts and summary formatting."""


def calculate_discount(amount: float, tier: str) -> float:
    """Compute a clean tier-based discount."""
    if amount <= 0:
        return 0.0

    rates = {
        "gold": 0.20,
        "silver": 0.10,
        "bronze": 0.05,
    }
    rate = rates.get(tier, 0.0)
    return round(amount * rate, 2)
