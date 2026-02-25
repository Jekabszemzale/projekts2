from database import get_connection
from datetime import datetime

def parse_dt(value):
    if value:
        try:
            return datetime.fromisoformat(value)
        except:
            return None
    return None

def dabut_lietotaja_uzdevumus(user_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT id, teksts, pabeigts, atgadinajums
        FROM tasks
        WHERE user_id=?
    """, (user_id,))
    rows = cur.fetchall()
    conn.close()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "teksts": row[1],
            "pabeigts": bool(row[2]),
            "atgadinajums": parse_dt(row[3])
        })
    return tasks

def dabut_visus_uzdevumus():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""
        SELECT tasks.id, tasks.teksts, tasks.pabeigts, tasks.atgadinajums, users.lietotajvards
        FROM tasks
        JOIN users ON tasks.user_id = users.id
    """)
    rows = cur.fetchall()
    conn.close()

    tasks = []
    for row in rows:
        tasks.append({
            "id": row[0],
            "teksts": row[1],
            "pabeigts": bool(row[2]),
            "atgadinajums": parse_dt(row[3]),
            "lietotajs": row[4]
        })
    return tasks

def pievienot_uzdevumu(user_id, teksts, atgadinajums=None):
    conn = get_connection()
    cur = conn.cursor()
    reminder_str = atgadinajums.isoformat() if atgadinajums else None
    cur.execute(
        "INSERT INTO tasks (user_id, teksts, pabeigts, atgadinajums) VALUES (?, ?, 0, ?)",
        (user_id, teksts, reminder_str)
    )
    conn.commit()
    conn.close()

def atjaunot_statusu(task_id, done):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET pabeigts=? WHERE id=?", (int(done), task_id))
    conn.commit()
    conn.close()

def dzest_uzdevumu(task_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id=?", (task_id,))
    conn.commit()
    conn.close()
