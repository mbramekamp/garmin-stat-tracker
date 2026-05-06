from connector import Connector
from loader import Loader
from aggregator import Aggregator
from activity import Activity   
import os

class Importer():

    def import_activities(self, username: str):
        cn = Connector()
        fl = Loader()
        ag = Aggregator()

        read_files = cn.fetch_all_read_files(username)

        for dirpath, dirnames, filenames in os.walk("./data"):
            for filename in filenames:
                if filename.endswith(".fit"):
                    already_imported = any(filename in r for r in read_files)
                    if not already_imported:
                        records, sport = fl.load_fit_file(f"/{filename}")
                        distance, heart_rate, speed, altitude, duration = ag.aggregate_stat_lists(records)
                        act = Activity(sport, distance, heart_rate, speed, altitude, duration)
                        cn.persist_activity_in_db(act, username)
                        cn.persist_files_in_db(username, filename)
