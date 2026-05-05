import pandas as pd 
import datetime as dt

class Aggregator():

    def aggregate_stat_lists(self, records):
        distance = []
        speed = []
        heart_rate = []
        altitude = []

        print(records[-1])

        for r in records:
            distance.append(r.get("distance", None))
            speed.append(r.get("speed", None))
            heart_rate.append(r.get("heart_rate", None))
            altitude.append(r.get("altitude", None))
        
        distance_series = pd.Series(distance)
        speed_series = pd.Series(speed)
        heart_rate_series = pd.Series(heart_rate)
        altitude_series = pd.Series(altitude)
        duration = records[-1].get("timestamp") - records[0].get("timestamp", 0)
        duration = duration.total_seconds() / 60

        return distance_series, heart_rate_series, speed_series, altitude_series, duration