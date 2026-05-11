from flask import Flask, jsonify, request
import sqlite3
import os

app = Flask(__name__)

DATABASE = "database.db"


def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            judul TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


# Jalankan database saat aplikasi mulai
init_db()


@app.route("/")
def home():
    return jsonify({
        "nama_aplikasi": "API To-Do List",
        "status": "aktif",
        "platform": os.getenv("PLATFORM_NAME", "Railway")
    })


@app.route("/tasks", methods=["GET"])
def get_tasks():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "judul": row[1],
            "status": row[2]
        })

    conn.close()
    return jsonify(tasks)


@app.route("/tasks", methods=["POST"])
def add_task():
    data = request.get_json()

    if not data or "judul" not in data:
        return jsonify({
            "message": "Judul tugas wajib diisi"
        }), 400

    judul = data["judul"]

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO tasks (judul, status) VALUES (?, ?)",
        (judul, "belum selesai")
    )

    conn.commit()
    conn.close()

    return jsonify({
        "message": "Tugas berhasil ditambahkan"
    }), 201


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy"
    })


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)