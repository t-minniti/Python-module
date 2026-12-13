class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self._height = height
        self._age = age
        print(f"Plant created: {self.name}: "
              f"{round(self._height, 1)}cm, {self._age} days old\n")

    def set_height(self, height):
        if height < 0:
            print(f"{self.name}: Error, height can't be negative\n"
                  "Height update rejected")
        else:
            self._height = height

    def set_age(self, age):
        if age < 0:
            print(f"{self.name}: Error, age can't be negative\n"
                  "Age update rejected\n")
        else:
            self._age = age

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

    def show(self):
        print(f"Current state: {self.name}: "
              f"{round(self._height, 1)}cm, {self._age} days old")


if __name__ == "__main__":

    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)

    rose.set_height(25.0)
    rose.set_age(30)
    print(f"Height updated: {round(rose.get_height(), 1)}cm")
    print(f"Age updated: {rose.get_age()} days\n")

    rose.set_height(-1)
    rose.set_age(-1)

    rose.show()
