"""Clean baseline request handler."""

from __future__ import annotations

import json
from typing import Any, Dict


def parse_order_payload(raw_payload: str) -> Dict[str, Any]:
    """Safely parse and validate a JSON order payload."""
    data = json.loads(raw_payload)
    if not isinstance(data, dict):
        raise ValueError("Payload must be a JSON object")

    order_id = str(data.get("order_id", "")).strip()
    amount = float(data.get("amount", 0.0))
    if not order_id or amount < 0:
        raise ValueError("Invalid order fields")

    return {"order_id": order_id, "amount": round(amount, 2)}
