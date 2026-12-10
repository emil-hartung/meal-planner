import sqlite3

def search_db(query):
    conn = sqlite3.connect("foods.db")
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute(
        "SELECT name, protein, calories, carbs, fat, fibre FROM foods WHERE name LIKE ? ORDER BY protein DESC",
        (f"%{query}%",),
    )
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

if __name__ == "__main__":
    for food in search_db("chicken"):
        print(food)
        