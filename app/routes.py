"""HTTP endpoints for the user directory service."""

from flask import Flask, jsonify, request

from app.db import get_user_by_id, init_db
from app.utils import calculate_discount

app = Flask(__name__)
_conn = init_db()


@app.route("/users")
def get_user():
    """Return a user record by numeric ID."""
    user_id = request.args.get("id", type=int)
    if user_id is None:
        return jsonify({"error": "missing or invalid id"}), 400

    record = get_user_by_id(_conn, user_id)
    if record is None:
        return jsonify({"error": "user not found"}), 404

    return jsonify({"id": record[0], "name": record[1], "role": record[2]})


@app.route("/discount")
def get_discount():
    """Compute a discount for a given order amount and tier."""
    amount = request.args.get("amount", default=0.0, type=float)
    tier = request.args.get("tier", default="standard", type=str)
    return jsonify({"discount": calculate_discount(amount, tier)})
