import pandas as pd
from datetime import datetime

class Activity():

    distance: float
    duration: datetime
    sport_type: str
    pace: float

    average_heart_rate: int
    max_heart_rate: int
    min_heart_rate: int

    average_speed: float
    min_speed: float
    max_speed: float

    average_altitude: float
    max_altitude: float
    min_altitude: float

    def __init__(
                self,
                sport: list,
                distance_series: pd.Series,
                heart_rate: pd.Series,
                speed: pd.Series,
                altitude: pd.Series,
                duration: datetime,
                ):
        self.sport_type = sport[0].get("sport", None)
        self.distance = distance_series.max()
        self.duration = duration
        self.pace = float(duration) / (distance_series.max() / 1000) 
        self.average_heart_rate = int(heart_rate.median())
        self.max_heart_rate = int(heart_rate.max())
        self.min_heart_rate = int(heart_rate.min())
        self.average_speed = speed.median() * 3.6
        self.max_speed = speed.max() * 3.6
        self.min_speed = speed.min() * 3.6
        self.average_altitude = altitude.median()
        self.max_altitude = altitude.max()
        self.min_altitude = altitude.min()
        
    def print_activity(self):
        print(
            f"sport type: {self.sport_type}\n"
            f"distance: {self.distance}\n"
            f"duration: {self.duration}"
            f"pace: {self.pace}"
            f"average heart rate: {self.average_heart_rate}\n"
            f"max heart rate: {self.max_heart_rate}\n"
            f"min heart rate: {self.min_heart_rate}\n"
            f"average speed: {self.average_speed}\n"
            f"max speed: {self.max_speed}\n"
            f"min speed: {self.min_speed}\n"
            f"average altitude: {self.average_altitude}\n"
            f"max altitude: {self.max_altitude}\n"
            f"min altitude: {self.min_altitude}\n"
            )

