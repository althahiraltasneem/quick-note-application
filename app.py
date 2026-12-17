from flask import Flask, request, jsonify, render_template
import sqlite3
from datetime import datetime

app = Flask(__name__)

def get_db():
    conn = sqlite3.connect("notes.db")
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            text TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/notes", methods=["POST"])
def save_note():
    data = request.get_json(silent=True) or {}
    note = data.get("text", "").strip()

    if not note:
        return jsonify({"error": "Note cannot be empty"}), 400

    conn = get_db()
    conn.execute(
        "INSERT INTO notes (text, created_at) VALUES (?, ?)",
        (note, datetime.now().isoformat())
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "Note saved successfully"}), 201

@app.route("/notes", methods=["GET"])
def get_notes():
    conn = get_db()
    notes = conn.execute(
        "SELECT * FROM notes ORDER BY id DESC"
    ).fetchall()
    conn.close()

    return jsonify([dict(note) for note in notes])

if __name__ == "__main__":
    init_db()
    app.run(debug=True)