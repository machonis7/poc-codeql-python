"""HTTP endpoints for the user directory service."""

from flask import Flask, jsonify, request

from app.db import find_users_by_name, get_user_by_id, init_db
from app.utils import calculate_discount, compute_loyalty_bonus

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


@app.route("/users/search")
def search_users():
    """POC Demo 1 (Taint Flow Source): passes unsanitized query param to app/db.py."""
    username = request.args.get("username", "")
    rows = find_users_by_name(_conn, username)
    return jsonify([{"id": r[0], "name": r[1], "role": r[2]} for r in rows])


@app.route("/loyalty")
def loyalty_bonus():
    """Expose loyalty bonus calculation."""
    points = request.args.get("points", default=0, type=int)
    is_vip = request.args.get("vip", default=False, type=bool)
    return jsonify({"bonus": compute_loyalty_bonus(points, is_vip)})

