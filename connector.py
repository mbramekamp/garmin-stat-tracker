import sqlite3
from activity import Activity
import os

class Connector():

    def initialize_database(self, username: str) -> bool:
        
        for dirpath, dirnames, filenames in os.walk("./databases"):
            for filename in filenames:
                if filename in username:
                    print(f"Database for User: {username} already exists")
                    return False

        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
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

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS files(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    filename TEXT
                )
            """)

            connection.commit()
            connection.close()
            return True

        except Exception as e:
            print(f"Failed to create database")
            return False
        

    def persist_files_in_db(self, username: str, filename: str) -> bool:
        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO files(filename) VALUES (?)
            """, (filename,))

            connection.commit()
            connection.close()

            return True
        
        except Exception as e:
            print(f"Error while persisting filename into db: {e}")
            return False

    def persist_activity_in_db(self, activity: Activity, username: str) -> bool:
        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            cursor.execute("""
                INSERT INTO activity(sport_type, duration, distance, pace, average_heart_rate, max_heart_rate, min_heart_rate, average_speed, max_speed, min_speed, average_altitude, max_altitude, min_altitude)
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?,?)
            """, (activity.sport_type, activity.duration, activity.distance, activity.pace, activity.average_heart_rate, activity.max_heart_rate, activity.min_heart_rate, activity.average_speed, activity.max_speed, activity.min_speed, activity.average_altitude, activity.max_altitude, activity.min_altitude))
            connection.commit()
            connection.close()
            print("Successfully added Activity to Database!")
            return True
        except Exception as e:

            print(f"Error while persisting activity in db: {e}")

            return False

    def fetch_all_running(self, username: str):

        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            result =  cursor.execute("""
                SELECT * FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchall()

        except Exception as e:
            print(f"Error while fetching activities from db: {e}")

    def fetch_average_heart_rate_for_all(self, username: str):
        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(average_heart_rate) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()
        
        except Exception as e:

            print(f"Error while fetching activities from db: {e}")

    def fetch_average_distance_for_all(self, username: str):
        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(distance) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()
        
        except Exception as e:

            print(f"Error while fetching activities from db: {e}")

    def fetch_average_speed_for_all(self, username: str):
        try: 
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(average_speed) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()

        except Exception as e:

            print(f"Error while fetching activities from db: {e}")

    def fetch_average_pace_for_all(self, username: str):
        try: 
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(pace) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()
        
        except Exception as e:

            print(f"Error while fetching activities from db: {e}")

    def fetch_all_read_files(self, username: str):
        
        try:
            connection = sqlite3.connect(f"./databases/{username}.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT filename FROM files
            """)

            return result.fetchall()
        
        except Exception as e:
            
            print(f"Error while fetching files from db: {e}")