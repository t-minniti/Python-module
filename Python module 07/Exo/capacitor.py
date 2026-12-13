from ex1 import HealingCreatureFactory, TransformCreatureFactory


def test_heal(creature) -> None:
    print(creature.describe())
    print(creature.attack())
    print(creature.heal())


def test_healing_factory(factory) -> None:
    print("Testing Creature with healing capability")
    base = factory.create_base()
    print(" base:")
    test_heal(base)
    evolved = factory.create_evolved()
    print(" evolved:")
    test_heal(evolved)


def test_transform(creature) -> None:
    print(creature.describe())
    print(creature.attack())
    print(creature.transform())
    print(creature.attack())
    print(creature.revert())


def test_transform_factory(factory) -> None:
    print("Testing Creature with transform capability")
    base = factory.create_base()
    print(" base:")
    test_transform(base)
    evolved = factory.create_evolved()
    print(" evolved:")
    test_transform(evolved)


def main() -> None:
    test_healing_factory(HealingCreatureFactory())
    print()
    test_transform_factory(TransformCreatureFactory())


if __name__ == "__main__":
    main()
