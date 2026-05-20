class Mouse:
    color = ""
    brand = ""
    model = ""

    def __init__(self, color, brand, model):
        self.color = color
        self.brand = brand
        self.model = model

    def click(self):
        print("The mouse clicks")
