import sqlite3

conn = sqlite3.connect("flashchallenger.db")

def init_db():
    conn.execute(
        "CREATE TABLE IF NOT EXISTS challenges ("
        "id INTEGER PRIMARY KEY AUTOINCREMENT, "
        "text TEXT NOT NULL, "
        "category TEXT NOT NULL)"
    )
    conn.commit()

def random_challenge_in_category(category, used=()):
    used = tuple(used)
    sql = "SELECT id, text FROM challenges WHERE category = ?"

    if used:
        placeholders = ", ".join("?" for _ in used)
        sql += f" AND id NOT IN ({placeholders})"

    sql += " ORDER BY RANDOM() LIMIT 1"
    return conn.execute(sql, (category, *used)).fetchone()

def random_challenge(used=()):
    marks = ",".join("?" * len(used))
    sql = f"SELECT id, text FROM challenges WHERE id NOT IN ({marks}) ORDER BY RANDOM() LIMIT 1"
    return conn.execute(sql, tuple(used)).fetchone()