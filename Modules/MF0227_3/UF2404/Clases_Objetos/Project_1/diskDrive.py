class DiskDrive:
    model = ""
    brand = ""

    def __init__(self, model, brand):
        self.brand = brand
        self.model = model

    def load_disk(self):
        print("Disk loaded")
