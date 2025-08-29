from models import CURSOR, CONN

class Locker:
    def __init__(self, id, player_name, sport, equipment):
        self.id = id
        self.player_name = player_name
        self.sport = sport
        self.equipment = equipment

    def __repr__(self):
        return f"<Locker {self.id}: {self.player_name} ({self.sport}) - Equipment: {self.equipment}>"

    # --- Table Setup ---
    @classmethod
    def create_table(cls):
        CURSOR.execute("""
            CREATE TABLE IF NOT EXISTS lockers (
                id INTEGER PRIMARY KEY,
                player_name TEXT,
                sport TEXT,
                equipment TEXT
            )
        """)
        CONN.commit()

    
    @classmethod
    def create(cls, player_name, sport, equipment):
        CURSOR.execute("INSERT INTO lockers (player_name, sport, equipment) VALUES (?, ?, ?)",
                       (player_name, sport, equipment))
        CONN.commit()
        return cls(CURSOR.lastrowid, player_name, sport, equipment)

    @classmethod
    def all(cls):
        rows = CURSOR.execute("SELECT * FROM lockers").fetchall()
        return [cls(*row) for row in rows]

    @classmethod
    def find_by_name(cls, name):
        row = CURSOR.execute("SELECT * FROM lockers WHERE player_name = ?", (name,)).fetchone()
        return cls(*row) if row else None

    def update(self, player_name=None, sport=None, equipment=None):
        self.player_name = player_name or self.player_name
        self.sport = sport or self.sport
        self.equipment = equipment or self.equipment
        CURSOR.execute(
            "UPDATE lockers SET player_name=?, sport=?, equipment=? WHERE id=?",
            (self.player_name, self.sport, self.equipment, self.id)
        )
        CONN.commit()

    def delete(self):
        CURSOR.execute("DELETE FROM lockers WHERE id=?", (self.id,))
        CONN.commit()
