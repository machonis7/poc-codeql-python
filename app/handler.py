"""Request handler with intentional security, lint, complexity, and duplication defects."""

from __future__ import annotations

import json
import os  # F401: unused import (Ruff)
import pickle  # S403: insecure module (Ruff)
import subprocess
from typing import Any, Dict, List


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


# Intentional defect 1: Bandit B602 + Ruff S602 (shell=True command execution) & B006 (mutable default)
def export_archive(target_name: str, extra_flags: List[str] = []) -> int:
    command = f"tar -czf /tmp/archive.tgz {target_name} {' '.join(extra_flags)}"
    completed = subprocess.run(command, shell=True, check=False)
    return completed.returncode


# Intentional defect 2: Bandit B301 + Ruff S301 (unsafe deserialization via pickle)
def load_cached_session(raw_bytes: bytes) -> Any:
    return pickle.loads(raw_bytes)


# Intentional defect 3: Ruff C901 (high cyclomatic complexity > 10)
def evaluate_order_routing(region: str, tier: str, amount: float, urgent: bool, fragile: bool, vip: bool) -> str:
    if region == "eu":
        if tier == "gold" and amount > 500:
            return "eu-priority" if urgent else "eu-express"
        if fragile and vip:
            return "eu-whiteglove"
        if amount > 1000:
            return "eu-insured"
        return "eu-standard"
    if region == "us":
        if tier == "gold" or vip:
            return "us-priority" if urgent else "us-fast"
        if fragile and amount > 200:
            return "us-care"
        return "us-standard"
    if urgent and vip:
        return "global-priority"
    return "global-standard"


# Intentional defect 4: Duplicated code blocks (detected by jscpd)
def summarize_daily_orders(records: List[Dict[str, float]]) -> Dict[str, float]:
    total = 0.0
    valid_count = 0
    peak = 0.0
    for item in records:
        amount = float(item.get("amount", 0.0))
        if amount <= 0.0:
            continue
        if item.get("status") != "approved":
            continue
        normalized = round(amount, 2)
        total += normalized
        valid_count += 1
        if normalized > peak:
            peak = normalized
    average = round(total / valid_count, 2) if valid_count > 0 else 0.0
    return {"total": round(total, 2), "avg": average, "peak": peak}


def summarize_weekly_orders(records: List[Dict[str, float]]) -> Dict[str, float]:
    total = 0.0
    valid_count = 0
    peak = 0.0
    for item in records:
        amount = float(item.get("amount", 0.0))
        if amount <= 0.0:
            continue
        if item.get("status") != "approved":
            continue
        normalized = round(amount, 2)
        total += normalized
        valid_count += 1
        if normalized > peak:
            peak = normalized
    average = round(total / valid_count, 2) if valid_count > 0 else 0.0
    return {"total": round(total, 2), "avg": average, "peak": peak}
