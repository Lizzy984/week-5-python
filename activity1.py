# Smartphone class
class Smartphone:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def make_call(self, number):
        print(f"Calling {number} from {self.model}")

    def phone_info(self):
        print(f"Brand: {self.brand}, Model: {self.model}")

# Inherited class (GamingPhone)
class GamingPhone(Smartphone):
    def __init__(self, brand, model, refresh_rate):
        super().__init__(brand, model)
        self.refresh_rate = refresh_rate

    def play_game(self, game):
        print(f"Playing {game} on {self.model} at {self.refresh_rate}Hz")

# Create objects
phone1 = Smartphone("Samsung", "Galaxy S23")
phone2 = GamingPhone("Asus", "ROG Phone 7", 144)

# Use methods
phone1.phone_info()
phone1.make_call("0715027595")

phone2.phone_info()
phone2.play_game("PUBG")