from connector import Connector
from loader import Loader
from aggregator import Aggregator
from activity import Activity   
import os

cn = Connector()
fl = Loader()
ag = Aggregator()
for dirpath, dirnames, filenames in os.walk("./data"):
    for filename in filenames:
        if filename.endswith(".fit"):
            records, sport = fl.load_fit_file(f"/{filename}")
            distance, heart_rate, speed, altitude, duration = ag.aggregate_stat_lists(records)
            act = Activity(sport, distance, heart_rate, speed, altitude, duration)
            cn.persist_activity_in_db(act)