from garmin_fit_sdk import Stream, Decoder

class Loader():

    def load_fit_file(self, filename) -> tuple:
            stream = Stream.from_file(f"./data/{filename}")
            decoder = Decoder(stream)
            messages, errors = decoder.read()
            records = messages.get("record_mesgs", [])
            sport = messages.get("sport_mesgs", [])

            return records, sport