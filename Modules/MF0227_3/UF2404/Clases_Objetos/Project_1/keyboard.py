class Keyboard:
    color = ""
    brand = ""
    model = ""

    def __init__(self, color, brand, model):
        self.color = color
        self.brand = brand
        self.model = model

    def write_something(self):
        print("You write something")
