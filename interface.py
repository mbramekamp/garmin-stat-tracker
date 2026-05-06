from textual import work
from textual.app import App, ComposeResult
from textual.screen import Screen
from textual.widgets import DataTable, Footer, Header, Static, Digits, Input, Button
from connector import Connector
from importer import Importer

class StatsTableScreen(Screen):

    BINDINGS = [("escape", "app.pop_screen", "Pop Screen")]

    def compose(self) -> ComposeResult:
        yield Header(show_clock=True, name="Table Screen")
        yield DataTable(show_header=True, classes="data-table")
        yield Footer()

    def on_mount(self) -> None:
        cn = Connector()
        rows = cn.fetch_all_running(app.active_user)
        table = self.query_one(DataTable)
        table.zebra_stripes = True
        table.add_columns("id", "sport_type", "duration", "distance", "pace", "average_heart_rate", "max_heart_rate", "min_heart_rate", "average_speed", "max_speed", "min_speed", "average_altitude", "max_altitude", "min_altitude")
        table.add_rows(rows)

class UserLoginScreen(Screen):
    BINDINGS = [("escape", "app.pop_screen", "Pop Screen")]

    def compose(self) -> ComposeResult:
        yield Header()
        yield Input(placeholder="Enter name:", classes="card", id="username-input")
        yield Button("login")
        yield Footer()

    def on_button_pressed(self, event: Button.Pressed) -> None:
        self.dismiss(result=self.query_one("#username-input", Input).value)


class StatInterface(App):
    active_user: str = ""

    CSS_PATH="./style.tcss"
    BINDINGS = [("d", "push_screen('stats_table_screen'), 'StatsTableScreen'")]
    SCREENS = {"stats_table_screen": StatsTableScreen, "user-login-screen": UserLoginScreen}

    def compose(self) -> ComposeResult:

        yield Header(show_clock=True, name="Statistical Interface")
        yield Static(content="Garmin Statistical Interface for viewing enhanced data!", classes="header-card", id="hello")
        yield Digits(f"0 bpm", classes="card", id="hr")
        yield Digits(f"0 km", classes="card", id="dist")
        yield Digits(f"0 km/h", classes="card", id="speed")
        yield Digits(f"0 min/km", classes="card", id="pace")
        yield Footer()

    async def on_mount(self) -> None:

       self.initialize_application()


    @work
    async def initialize_application(self):
        username = await self.push_screen_wait(UserLoginScreen())
        self.active_user = username
        im = Importer()
        cn = Connector()


        db_init = cn.initialize_database(username)

        if db_init == True:
            im.import_activities(username)

        average_heart_rate = cn.fetch_average_heart_rate_for_all(username)
        average_distance = cn.fetch_average_distance_for_all(username)
        average_speed = cn.fetch_average_speed_for_all(username)
        average_pace = cn.fetch_average_pace_for_all(username)
        
        self.query_one("#hr", Digits).border_title = "Average Heart Rate"
        self.query_one("#dist", Digits).border_title = "Average Activity Distance"
        self.query_one("#speed", Digits).border_title = "Average Speed"
        self.query_one("#pace", Digits).border_title = "Average Pace /km"

        self.query_one("#hello", Static).update(f"Hello {self.active_user}!")
        self.query_one("#hr", Digits).update(f"{average_heart_rate[0]:.2f} bpm")
        self.query_one("#dist", Digits).update(f"{average_distance[0]:.2f} km")
        self.query_one("#speed", Digits).update(f"{average_speed[0]:.2f} km/h")
        self.query_one("#pace", Digits).update(f"{average_pace[0]:.2f} min/km")

if __name__ == "__main__":
    app = StatInterface()
    app.run()