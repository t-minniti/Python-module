class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(
            f"Created: {self.name}: {round(self.height, 1)}cm, "
            f"{self.age} days old")


if __name__ == "__main__":

    p1 = Plant("Rose", 25.0, 30)
    p2 = Plant("Oak", 200.0, 365)
    p3 = Plant("Cactus", 5.0, 90)
    p4 = Plant("Sunflower", 80.0, 45)
    p5 = Plant("Fern", 15.0, 120)

    print("=== Plant Factory Output ===")
    p1.show()
    p2.show()
    p3.show()
    p4.show()
    p5.show()
