class Smartphone:
    def __init__(self, brand, model, storage, color, battery_level=100):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.color = color
        self.battery_level = battery_level  # percentage

    def display_specs(self):
        specs = (f"Brand: {self.brand}\n"
                 f"Model: {self.model}\n"
                 f"Storage: {self.storage}GB\n"
                 f"Color: {self.color}\n"
                 f"Battery Level: {self.battery_level}%\n")
        return specs
    def charge(self, minutes):
        charge_rate = 1  # percent per minute
        charge_amount=minutes*charge_rate
        self.battery_level = min(100, self.battery_level + charge_amount)
        print(f"{self.model} charged for {minutes} minutes to {self.battery_level}%")

class Smartwatch(Smartphone):
    def __init__(self, brand, model, storage, color, battery_level=100, strap_material="Leather"):
        super().__init__(brand, model, storage, color, battery_level)
        self.strap_material = strap_material

    def display_specs(self):
        specs = super().display_specs()
        specs += f"Strap Material: {self.strap_material}\n"
        return specs
    
print("--- Creating a Smartphone ---")
my_phone = Smartphone("Apple", "iPhone 16", 128, "Black", 85)
my_phone.charge(50)
print(my_phone.display_specs())
print("\n")
    
print("--- Creating a Smartwatch ---")
my_watch = Smartwatch("Samsung", "Galaxy Watch 6", 16, "Silver", battery_level=100, strap_material="Leather")
my_watch.charge(30)
print(my_watch.display_specs())
print("\n")