import sqlite3


connection = sqlite3.connect("mats.db")

cursor = connection.cursor()

cursor.execute("""

CREATE TABLE IF NOT EXISTS activity(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    sport_type TEXT,
    duration DATETIME,
    distance NUMERIC,
    pace NUMERIC,
    average_heart_rate INTEGER,
    max_heart_rate INTEGER,
    min_heart_rate INTEGER,
    average_speed NUMERIC,
    max_speed NUMERIC,
    min_speed NUMERIC,
    average_altitude NUMERIC,
    max_altitude NUMERIC,
    min_altitude NUMERIC
)
""")

connection.commit()
connection.close()



