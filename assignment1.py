# Created by Sarota Raphael

# Parent Class
class Smartphone:
    def __init__(self, phone_brand, phone_model, phone_price):
        self.phone_brand = phone_brand
        self.phone_model = phone_model
        self.phone_price = phone_price

    def show_phone_details(self):
        print("Brand:", self.phone_brand)
        print("Model:", self.phone_model)
        print("Price:", self.phone_price)

# Child Class (Inheritance )
class Smartwatch(Smartphone):
    def __init__(self, watch_brand, watch_model, watch_price, is_touchscreen):
        # Call parent constructor
        super().__init__(watch_brand, watch_model, watch_price)
        self.is_touchscreen = is_touchscreen

    def show_phone_details(self):
        super().show_phone_details()
        print("Touchscreen:", self.is_touchscreen)


# Creating objects
my_phone = Smartphone("Samsung", "Galaxy S24", 900)
my_watch = Smartwatch("Apple", "Watch Series 9", 400, True)

# Showing details
my_phone.show_phone_details()
print("----")
my_watch.show_phone_details()
