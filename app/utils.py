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


def compute_loyalty_bonus(points: int, is_vip: bool) -> int:
    """POC Demo 2 (Logical Quality Bug for security-and-quality): uninitialized local variable."""
    if points > 0:
        bonus = points // 10
    elif is_vip:
        bonus = 50
    return bonus

