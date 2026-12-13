from ex0 import FlameFactory, AquaFactory


def test_factory(factory) -> tuple:
    print("Testing factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack(), "\n")
    return base, evolved


def test_battle(base1, base2) -> None:
    print("Testing battle")
    print(base1.describe(), "\n vs.")
    print(base2.describe(), "\n fight!")
    print(base1.attack())
    print(base2.attack())


def main() -> None:
    base_flame, _ = test_factory(FlameFactory())
    base_aqua, _ = test_factory(AquaFactory())
    test_battle(base_flame, base_aqua)


if __name__ == "__main__":
    main()
