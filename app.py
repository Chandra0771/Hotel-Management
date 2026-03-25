from flask import Flask, render_template, request, jsonify, session
import uuid

app = Flask(__name__)
app.secret_key = "grandpalace-secret-2024"

# In-memory store (resets on server restart — fine for demo)
customers = []
rate_per_day = 150

STATUS_RESERVED   = "Reserved"
STATUS_CHECKED_IN = "Checked-In"


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/state", methods=["GET"])
def get_state():
    reserved   = sum(1 for c in customers if c["status"] == STATUS_RESERVED)
    checked_in = sum(1 for c in customers if c["status"] == STATUS_CHECKED_IN)
    revenue    = sum(c["days"] * rate_per_day
                     for c in customers if c["status"] == STATUS_CHECKED_IN)
    return jsonify({
        "customers": customers,
        "rate": rate_per_day,
        "stats": {
            "total": len(customers),
            "reserved": reserved,
            "checked_in": checked_in,
            "revenue": revenue,
        }
    })


@app.route("/api/rate", methods=["POST"])
def set_rate():
    global rate_per_day
    data = request.json
    try:
        r = int(data.get("rate", 0))
        if r <= 0:
            raise ValueError
        rate_per_day = r
        return jsonify({"ok": True, "rate": rate_per_day})
    except (ValueError, TypeError):
        return jsonify({"ok": False, "error": "Rate must be a positive number."}), 400


@app.route("/api/book", methods=["POST"])
def book():
    data  = request.json
    name  = (data.get("name") or "").strip()
    room  = (data.get("room") or "").strip()
    days  = data.get("days")

    if not all([name, room, days]):
        return jsonify({"ok": False, "error": "Please fill in all fields."}), 400

    try:
        days = int(days)
        if days <= 0:
            raise ValueError
    except (ValueError, TypeError):
        return jsonify({"ok": False, "error": "Days must be a positive number."}), 400

    if any(c["room"] == room for c in customers):
        return jsonify({"ok": False, "error": f"Room {room} is already booked."}), 409

    customers.append({
        "id":     str(uuid.uuid4()),
        "name":   name,
        "room":   room,
        "days":   days,
        "status": STATUS_RESERVED,
    })
    return jsonify({"ok": True})


@app.route("/api/checkin", methods=["POST"])
def checkin():
    room = (request.json.get("room") or "").strip()
    for c in customers:
        if c["room"] == room:
            if c["status"] == STATUS_CHECKED_IN:
                return jsonify({"ok": False, "error": f"{c['name']} is already checked in."}), 400
            c["status"] = STATUS_CHECKED_IN
            return jsonify({"ok": True, "name": c["name"]})
    return jsonify({"ok": False, "error": f"No booking found for room {room}."}), 404


@app.route("/api/checkout", methods=["POST"])
def checkout():
    room = (request.json.get("room") or "").strip()
    for c in customers:
        if c["room"] == room:
            bill = c["days"] * rate_per_day
            customers.remove(c)
            return jsonify({"ok": True, "name": c["name"],
                            "days": c["days"], "bill": bill})
    return jsonify({"ok": False, "error": f"No guest found in room {room}."}), 404


if __name__ == "__main__":
    app.run(debug=True)
