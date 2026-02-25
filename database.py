import sqlite3

DB_NAME = "todo.db"

def get_connection():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = get_connection()
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            lietotajvards TEXT UNIQUE NOT NULL,
            parole TEXT NOT NULL,
            loma TEXT NOT NULL
        );
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            teksts TEXT NOT NULL,
            pabeigts INTEGER NOT NULL DEFAULT 0,
            atgadinajums TEXT,
            FOREIGN KEY(user_id) REFERENCES users(id)
        );
    """)

    cur.execute("SELECT * FROM users WHERE lietotajvards='admin'")
    if not cur.fetchone():
        cur.execute(
            "INSERT INTO users (lietotajvards, parole, loma) VALUES (?, ?, ?)",
            ("admin", "admin123", "admin")
        )

    conn.commit()
    conn.close()
