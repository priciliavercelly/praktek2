from flask import Flask, jsonify, request
import sqlite3
import os

app = Flask(__name__)

DATABASE = 'database.db'

# Membuat database
def init_db():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        judul TEXT NOT NULL,
        status TEXT NOT NULL
    )
    ''')

    conn.commit()
    conn.close()

# Endpoint utama
@app.route('/')
def home():
    return jsonify({
        "nama_aplikasi": "API To-Do List",
        "status": "aktif",
        "platform": os.getenv("PLATFORM_NAME", "Local")
    })

# Endpoint tampil semua tugas
@app.route('/tasks', methods=['GET'])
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

# Endpoint tambah tugas
@app.route('/tasks', methods=['POST'])
def add_task():
    data = request.get_json()

    judul = data['judul']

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
    })

# Health check
@app.route('/health')
def health():
    return jsonify({
        "status": "healthy"
    })

if __name__ == '__main__':
    init_db()

    port = int(os.environ.get('PORT', 5000))

    app.run(host='0.0.0.0', port=port)