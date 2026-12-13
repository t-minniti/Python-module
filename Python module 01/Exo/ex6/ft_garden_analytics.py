class Plant:
    class Stats:
        def __init__(self):
            self.grow_count = 0
            self.age_count = 0
            self.show_count = 0

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age
        self.stats = Plant.Stats()

    def add_age(self, value: int = 1):
        self.age = self.age + value
        self.stats.age_count += 1

    def grow(self, value):
        self.height = self.height + value
        self.stats.grow_count += 1

    def show(self):
        print(f"{self.name.capitalize()}: {round(self.height, 1)}cm, "
              f"{self.age} days old")
        self.stats.show_count += 1

    @staticmethod
    def older_than_year(age):
        if age > 365:
            return True
        return False

    @classmethod
    def anonymous(cls):
        return cls("Unknown plant", 0.0, 0)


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
        self.shade_count = 0

    def produce_shade(self):
        self.shade = True
        print(f"Tree {self.name} now produces a shade of "
              f"{round(self.height, 1)}cm long and "
              f"{round(self.trunk, 1)}cm wide.")
        self.shade_count += 1

    def show(self):
        super().show()
        print(f"Trunk diameter: {round(self.trunk, 1)}cm")


class Seed(Flower):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age, color)
        self.seeds = 0

    def bloom(self):
        super().bloom()
        self.seeds = 42

    def show(self):
        super().show()
        print(f"Seeds: {self.seeds}")


def display_stats(plant):
    if isinstance(plant, Tree):
        print(f"Stats: {plant.stats.grow_count} grow, "
              f"{plant.stats.age_count} age, "
              f"{plant.stats.show_count} show")
        print(f"{plant.shade_count} shade")
    else:
        print(f"Stats: {plant.stats.grow_count} grow, "
              f"{plant.stats.age_count} age, "
              f"{plant.stats.show_count} show")


if __name__ == "__main__":

    print("=== Garden statistics ===")
    print("=== Check year-old")
    result = Plant.older_than_year(30)
    print(f"Is 30 days more than a year? -> {result}")
    result = Plant.older_than_year(400)
    print(f"Is 400 days more than a year? -> {result}")

    print("\n=== Flower")

    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    display_stats(rose)

    print("\n=== Tree")

    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[statistics for Oak]")
    display_stats(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    display_stats(oak)

    print("\n=== Seed")

    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.add_age(20)
    sunflower.grow(30)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    display_stats(sunflower)

    print("\n=== Anonymous")

    anonymous = Plant.anonymous()
    anonymous.show()
    print("[statistics for Unknown plant]")
    display_stats(anonymous)
