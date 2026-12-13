class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def add_age(self):
        self.age = self.age + 1

    def grow(self, value):
        self.height = self.height + value

    def show(self):
        print(f"{self.name.capitalize()}: {round(self.height, 1)}cm, "
              f"{self.age} days old")


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.blooming = False

    def bloom(self):
        self.blooming = True

    def show(self):
        super().show()
        print(f"Color: {self.color}")
        if not self.blooming:
            print(f"{self.name.capitalize()} has not bloomed yet")
        else:
            print(f"{self.name.capitalize()} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk = trunk_diameter
        self.shade = False

    def produce_shade(self):
        self.shade = True
        print(f"Tree {self.name} now produces a shade of "
              f"{round(self.height, 1)}cm long and "
              f"{round(self.trunk, 1)}cm wide.")

    def show(self):
        super().show()
        print(f"Trunk diameter: {round(self.trunk, 1)}cm")


class Vegetable(Plant):
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest = harvest_season
        self.nutritional = nutritional_value

    def add_age(self):
        super().add_age()
        self.nutritional = self.nutritional + 1

    def grow(self, value):
        super().grow(value)

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest}")
        print(f"Nutritional value: {self.nutritional}")


if __name__ == "__main__":

    print("=== Garden Plant Types ===")
    print("=== Flower")

    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")

    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")

    tomato = Vegetable("Tomato", 5.0, 10, "April", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for _ in range(20):
        tomato.add_age()
        tomato.grow(2.1)
    tomato.show()
