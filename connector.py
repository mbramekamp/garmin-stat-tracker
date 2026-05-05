import sqlite3
from activity import Activity

class Connector():

    def persist_activity_in_db(self, activity: Activity) -> bool:
        try:
            connection = sqlite3.connect("mats.db")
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

            connection.close()
            print(f"Error while persisting activity in db: {e}")

            return False

    def fetch_all_running(self):

        try:
            connection = sqlite3.connect("mats.db")
            cursor = connection.cursor()

            result =  cursor.execute("""
                SELECT * FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchall()

        except Exception as e:
            connection.close()
            print(f"Error while fetching activities from db: {e}")

    def fetch_average_heart_rate_for_all(self):
        try:
            connection = sqlite3.connect("mats.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(average_heart_rate) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()
        
        except Exception as e:

            connection.close()
            print(f"Error while fetching activities from db: {e}")

    def fetch_average_distance_for_all(self):
        try:
            connection = sqlite3.connect("mats.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(distance) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()
        
        except Exception as e:

            connection.close()
            print(f"Error while fetching activities from db: {e}")

    def fetch_average_speed_for_all(self):
        try: 
            connection = sqlite3.connect("mats.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(average_speed) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()

        except Exception as e:

            connection.close()
            print(f"Error while fetching activities from db: {e}")

    def fetch_average_pace_for_all(self):
        try: 
            connection = sqlite3.connect("mats.db")
            cursor = connection.cursor()

            result = cursor.execute("""
                SELECT AVG(pace) FROM activity WHERE sport_type = 'running'
            """)

            return result.fetchone()
        
        except Exception as e:

            connection.close()
            print(f"Error while fetching activities from db: {e}")