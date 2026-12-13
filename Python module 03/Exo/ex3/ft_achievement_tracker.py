import random


ALL_ACHIEVEMENTS = [
    "Boss Slayer", "Speed Runner", "Untouchable", "Master Explorer",
    "Survivor", "Crafting Genius", "World Savior", "Strategist",
    "Unstoppable", "Collector Supreme", "Treasure Hunter", "First Steps",
    "Sharp Mind", "Hidden Path Finder"
]


def gen_player_achievements() -> set:
    nb_achievement = random.randint(1, len(ALL_ACHIEVEMENTS))
    random_achievement = set(random.sample(ALL_ACHIEVEMENTS, nb_achievement))
    return random_achievement


def show_player_achievements(players: list, achievements: dict) -> None:
    print("=== Achievement Tracker System ===\n")
    for player in players:
        print(f"Player {player}: {achievements[player]}\n")

    all_distinct = achievements["Alice"].union(
        achievements["Bob"], achievements["Charlie"], achievements["Dylan"])
    print(f"All distinct achievements: {all_distinct}\n")

    common = achievements["Alice"].intersection(
        achievements["Bob"], achievements["Charlie"], achievements["Dylan"])
    print(f"Common achievements: {common}\n")

    for player in players:
        others = set()
        for p in players:
            if p != player:
                others = others.union(achievements[p])
        unique = achievements[player].difference(others)
        print(f"Only {player} has: {unique}")

    print("\n")
    for player in players:
        missing = set(ALL_ACHIEVEMENTS).difference(achievements[player])
        print(f"{player} is missing: {missing}")


if __name__ == "__main__":

    players = ["Alice", "Bob", "Charlie", "Dylan"]
    achievements = {}

    for player in players:
        achievements[player] = gen_player_achievements()

    show_player_achievements(players, achievements)
