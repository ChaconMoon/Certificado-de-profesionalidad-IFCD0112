class Screen:
    color = ""
    brand = ""
    model = ""
    dimensions = ""

    def __init__(self, color, brand, model, dimensions):
        self.color = color
        self.brand = brand
        self.model = model
        self.dimensions = dimensions

    def turn_on(self):
        print("You turn in the screen")
