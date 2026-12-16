from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex0.creature import Creature
from ex0.factory import CreatureFactory
from ex1.capabilities import HealCapability, TransformCapability


def test_heal(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, HealCapability):
        print(creature.heal())


def test_healing_factory(factory: CreatureFactory) -> None:
    print("Testing Creature with healing capability")
    base = factory.create_base()
    print(" base:")
    test_heal(base)
    evolved = factory.create_evolved()
    print(" evolved:")
    test_heal(evolved)


def test_transform(creature: Creature) -> None:
    print(creature.describe())
    print(creature.attack())
    if isinstance(creature, TransformCapability):
        print(creature.transform())
        print(creature.attack())
        print(creature.revert())


def test_transform_factory(factory: CreatureFactory) -> None:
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
