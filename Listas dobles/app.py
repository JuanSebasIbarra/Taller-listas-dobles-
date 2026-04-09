from __future__ import annotations

from flask import Flask, jsonify, render_template, request

from services.bank_turn_service import BankTurnSystem

app = Flask(__name__)
turn_system = BankTurnSystem()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/state")
def get_state():
    return jsonify(
        {
            "accounts": turn_system.get_accounts(),
            "pending_turns": turn_system.get_pending_turns(),
            "history": turn_system.get_history(),
        }
    )


@app.post("/api/tickets")
def create_ticket():
    data = request.get_json(silent=True) or {}

    try:
        ticket = turn_system.create_ticket(
            customer_name=data.get("customer_name", ""),
            account_id=data.get("account_id", ""),
            transaction_type=data.get("transaction_type", ""),
            amount=float(data.get("amount", 0)),
            target_account_id=data.get("target_account_id") or None,
            priority=bool(data.get("priority", False)),
        )
    except (ValueError, KeyError) as error:
        return jsonify({"ok": False, "error": str(error)}), 400

    return jsonify({"ok": True, "ticket": ticket.to_dict()})


@app.post("/api/process-next")
def process_next():
    try:
        ticket = turn_system.process_next_turn()
    except ValueError as error:
        return jsonify({"ok": False, "error": str(error)}), 400

    return jsonify({"ok": True, "ticket": ticket.to_dict(), "accounts": turn_system.get_accounts()})


@app.post("/api/reset")
def reset():
    turn_system.reset()
    return jsonify({"ok": True})


if __name__ == "__main__":
    app.run(debug=True)
