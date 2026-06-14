class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")


if __name__ == "__main__":

    i = 0
    height = 25.0
    age = 30
    growth = 0.0
    myrose = Plant("Rose", height, age)

    print("=== Garden Plant Growth ===")
    myrose.show()

    while i < 7:
        i = i + 1
        print(f"=== Day {i} ===")
        myrose.height = myrose.height + 0.8
        myrose.age = myrose.age + 1
        growth = growth + 0.8
        myrose.show()
    print(f"Growth this week: {growth}cm")
