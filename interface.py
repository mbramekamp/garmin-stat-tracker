from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.widgets import DataTable, Footer, Header, Static
from connector import Connector

class StatsTableScreen(Screen):

    BINDINGS = [("escape", "app.pop_screen", "Pop Screen")]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True, name="Table Screen")
        yield DataTable(show_header=True, classes="data-table")
        yield Footer()

    def on_mount(self) -> None:
        cn = Connector()
        rows = cn.fetch_all_running()
        table = self.query_one(DataTable)
        table.zebra_stripes = True
        table.add_columns("id", "sport_type", "duration", "distance", "pace", "average_heart_rate", "max_heart_rate", "min_heart_rate", "average_speed", "max_speed", "min_speed", "average_altitude", "max_altitude", "min_altitude")
        table.add_rows(rows)


class StatInterface(App):
    CSS_PATH="./style.tcss"
    BINDINGS = [("d", "push_screen('stats_table_screen'), 'StatsTableScreen'")]
    SCREENS = {"stats_table_screen": StatsTableScreen}

    def compose(self) -> ComposeResult:

        cn = Connector()
        average_heart_rate = cn.fetch_average_heart_rate_for_all()
        average_distance = cn.fetch_average_distance_for_all()
        average_speed = cn.fetch_average_speed_for_all()
        average_pace = cn.fetch_average_pace_for_all()

        yield Header(show_clock=True, name="Statistical Interface")
        yield Static(content="Garmin Statistical Interface for viewing enhanced data!", classes="header-card")
        yield Static(content=f"Average HR:\n{average_heart_rate[0]:.2f}", classes="card", expand=True)
        yield Static(content=f"Average Distance:\n{average_distance[0]:.2f}", classes="card", expand=True)
        yield Static(content=f"Average Speed:\n{average_speed[0]:.2f}", classes="card", expand=True)
        yield Static(content=f"Average Pace (min/km):\n{average_pace[0]:.2f}", classes="card", expand=True)
        yield Footer()

if __name__ == "__main__":
    app = StatInterface()
    app.run()