import sqlite3

def setup():
    conn = sqlite3.connect('cricbuzz_stats.db')
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS players")
    cursor.execute('''CREATE TABLE players (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT, team TEXT, role TEXT, runs INTEGER, wickets INTEGER)''')

    players = [
        ('Virat Kohli', 'India', 'Batsman', 12898, 4),
        ('Rohit Sharma', 'India', 'Batsman', 10709, 8),
        ('Steve Smith', 'Australia', 'Batsman', 9120, 1),
        ('Babar Azam', 'Pakistan', 'Batsman', 5416, 0),
        ('Joe Root', 'England', 'Batsman', 11122, 50),
        ('Jasprit Bumrah', 'India', 'Bowler', 150, 320),
        ('Rashid Khan', 'Afghanistan', 'Bowler', 1200, 450),
        ('Hardik Pandya', 'India', 'All-rounder', 3500, 160),
        ('Ben Stokes', 'England', 'All-rounder', 5200, 190),
        ('Glenn Maxwell', 'Australia', 'All-rounder', 3800, 70)
    ]
    cursor.executemany("INSERT INTO players (name, team, role, runs, wickets) VALUES (?,?,?,?,?)", players)
    conn.commit()
    conn.close()
    print("✅ Bulk data added!")

if __name__ == "__main__":
    setup()