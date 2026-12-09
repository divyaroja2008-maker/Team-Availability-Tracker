
from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import sqlite3

app = Flask(__name__)

# Allow GitHub Pages to communicate with Render
CORS(app)

DATABASE = "team.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL,
            available INTEGER NOT NULL DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM members"
    ).fetchone()[0]

    if count == 0:
        members = [
            ("Arun", "Developer", 1),
            ("Priya", "Designer", 0),
            ("Kumar", "Tester", 1),
            ("Divya", "Frontend Developer", 1),
            ("Rahul", "Backend Developer", 0),
            ("Meena", "Project Manager", 1)
        ]

        conn.executemany(
            "INSERT INTO members (name, role, available) VALUES (?, ?, ?)",
            members
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/members", methods=["GET"])
def get_members():
    conn = get_db()

    members = conn.execute(
        "SELECT * FROM members ORDER BY id"
    ).fetchall()

    conn.close()

    return jsonify([
        {
            "id": member["id"],
            "name": member["name"],
            "role": member["role"],
            "available": bool(member["available"])
        }
        for member in members
    ])


@app.route("/members/<int:member_id>", methods=["PATCH"])
def update_member(member_id):
    data = request.get_json(silent=True)

    if (
        not isinstance(data, dict)
        or not isinstance(data.get("available"), bool)
    ):
        return jsonify({
            "error": "A boolean availability value is required"
        }), 400

    conn = get_db()

    member = conn.execute(
        "SELECT id FROM members WHERE id = ?",
        (member_id,)
    ).fetchone()

    if member is None:
        conn.close()
        return jsonify({"error": "Member not found"}), 404

    conn.execute(
        "UPDATE members SET available = ? WHERE id = ?",
        (int(data["available"]), member_id)
    )

    conn.commit()

    updated = conn.execute(
        "SELECT * FROM members WHERE id = ?",
        (member_id,)
    ).fetchone()

    conn.close()

    return jsonify({
        "id": updated["id"],
        "name": updated["name"],
        "role": updated["role"],
        "available": bool(updated["available"])
    })


init_db()


if __name__ == "__main__":
    app.run(debug=True)
