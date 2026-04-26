import sqlite3

def create_connection():
    """Database se connect karne ke liye centralized function"""
    try:
        # Isse aapke folder mein 'cricbuzz_stats.db' naam ki file ban jayegi
        conn = sqlite3.connect('cricbuzz_stats.db')
        return conn
    except Exception as e:
        print(f"Database Connection Error: {e}")
        return None

def setup_database():
    """Zaroori tables banane ke liye logic"""
    conn = create_connection()
    if conn:
        cursor = conn.cursor()
        
        # 1. Players Table (CRUD operations ke liye)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS players (
                player_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                team TEXT,
                role TEXT,
                runs INTEGER DEFAULT 0,
                wickets INTEGER DEFAULT 0
            )
        ''')
        
        # 2. Matches Table (Live data analytics ke liye)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS matches (
                match_id INTEGER PRIMARY KEY,
                series_name TEXT,
                team1 TEXT,
                team2 TEXT,
                status TEXT
            )
        ''')
        
        conn.commit()
        conn.close()
        print("Database and Tables created successfully!")

if __name__ == "__main__":
    setup_database()