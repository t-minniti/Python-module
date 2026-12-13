from ex0 import FlameFactory, AquaFactory
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex2 import NormalStrategy, AggressiveStrategy, DefensiveStrategy


class InvalidStrategyError(Exception):
    pass


def battle(opponents: list) -> None:
    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            opponent1 = opponents[i]
            opponent2 = opponents[j]
            creature1, strategy1 = opponent1
            creature2, strategy2 = opponent2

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
        (FlameFactory().create_base(), NormalStrategy()),
        (HealingCreatureFactory().create_base(), DefensiveStrategy()),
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
        (FlameFactory().create_base(), AggressiveStrategy()),
        (HealingCreatureFactory().create_base(), DefensiveStrategy())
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
        (AquaFactory().create_base(), NormalStrategy()),
        (HealingCreatureFactory().create_base(), DefensiveStrategy()),
        (TransformCreatureFactory().create_base(), AggressiveStrategy())
    ]
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")
    try:
        battle(opponents)
    except InvalidStrategyError as e:
        print(f"Battle error, aborting tournament: {e}")


if __name__ == "__main__":
    main()
