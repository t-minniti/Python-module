from ex0 import FlameFactory, AquaFactory
from ex0.factory import CreatureFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy
from ex2 import BattleStrategy, InvalidStrategyError


def battle(opponents: list[tuple[CreatureFactory, BattleStrategy]]) -> None:
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory1, strategy1 = opponents[i]
            factory2, strategy2 = opponents[j]
            creature1 = factory1.create_base()
            creature2 = factory2.create_base()

            print("\n* Battle *")
            print(creature1.describe())
            print(" vs.")
            print(creature2.describe())
            print(" now fight!")

            if not strategy1.is_valid(creature1):
                raise InvalidStrategyError(
                    f"Invalid Creature '{creature1.name}' for this {strategy1}"
                    f" strategy")
            if not strategy2.is_valid(creature2):
                raise InvalidStrategyError(
                    f"Invalid Creature '{creature2.name}' for this {strategy2}"
                    f" strategy"
                )

            print(strategy1.act(creature1))
            print(strategy2.act(creature2))


def main() -> None:
    print("Tournament 0 (basic)")
    print("[ (Flameling+Normal), (Healing+Defensive) ]")
    opponents = [
        (FlameFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
    ]
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        battle(opponents)
    except InvalidStrategyError as e:
        print(f"Battle error, aborting tournament: {e}")

    print("\nTournament 1 (error)")
    print("[ (Flameling+Aggressive), (Healing+Defensive) ]")
    opponents = [
        (FlameFactory(), AggressiveStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy())
    ]
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        battle(opponents)
    except InvalidStrategyError as e:
        print(f"Battle error, aborting tournament: {e}")

    print("\nTournament 2 (multiple)")
    print("[ (Aquabub+Normal), (Healing+Defensive), (Transform+Aggressive) ]")
    opponents = [
        (AquaFactory(), NormalStrategy()),
        (HealingCreatureFactory(), DefensiveStrategy()),
        (TransformCreatureFactory(), AggressiveStrategy())
    ]
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        battle(opponents)
    except InvalidStrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    main()
