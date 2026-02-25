from database import get_connection


def parbaudit_lietotaju(lietotajvards, parole):
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "SELECT id, lietotajvards, loma FROM users WHERE lietotajvards=? AND parole=?",
        (lietotajvards, parole)
    )

    row = cur.fetchone()
    conn.close()

    if row:
        return {
            "id": row[0],
            "lietotajvards": row[1],
            "loma": row[2]
        }

    return None


def izveidot_lietotaju(lietotajvards, parole, loma="user"):
    if not lietotajvards or not parole:
        return False, "Lietotājvārds un parole ir obligāti."

    conn = get_connection()
    cur = conn.cursor()

    try:
        cur.execute(
            "INSERT INTO users (lietotajvards, parole, loma) VALUES (?, ?, ?)",
            (lietotajvards, parole, loma)
        )
        conn.commit()
    except:
        conn.close()
        return False, "Lietotājvārds jau eksistē."

    conn.close()
    return True, "Lietotājs izveidots veiksmīgi."
