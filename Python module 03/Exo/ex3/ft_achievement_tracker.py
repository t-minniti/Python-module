import random


ALL_ACHIEVEMENTS = [
    "Boss Slayer", "Speed Runner", "Untouchable", "Master Explorer",
    "Survivor", "Crafting Genius", "World Savior", "Strategist",
    "Unstoppable", "Collector Supreme", "Treasure Hunter", "First Steps",
    "Sharp Mind", "Hidden Path Finder", "Night Owl", "Early Bird",
    "Lucky Star", "Iron Will", "Quick Learner", "Team Player",
    "Lone Wolf", "Dragon Slayer", "Gold Digger", "Pathfinder",
    "Sky Walker", "Deep Diver", "Fire Starter", "Ice Breaker",
    "Time Traveler", "Mind Reader"
]


def gen_player_achievements() -> set[str]:
    nb_achievement = random.randint(12, 18)
    return set(random.sample(ALL_ACHIEVEMENTS, nb_achievement))


def show_player_achievements(players: list[tuple[str, set[str]]]) -> None:
    print("=== Achievement Tracker System ===\n")

    all_distinct: set[str] = set()
    common = players[0][1]
    for name, achievements in players:
        print(f"Player {name}: {achievements}\n")
        all_distinct = all_distinct.union(achievements)
        common = common.intersection(achievements)
    print(f"All distinct achievements: {all_distinct}\n")
    print(f"Common achievements: {common}\n")

    for name, achievements in players:
        others: set[str] = set()
        for other_name, other_achievements in players:
            if other_name != name:
                others = others.union(other_achievements)
        print(f"Only {name} has: {achievements.difference(others)}")

    print("\n")
    for name, achievements in players:
        missing = set(ALL_ACHIEVEMENTS).difference(achievements)
        print(f"{name} is missing: {missing}")


if __name__ == "__main__":
    players = [
        ("Alice", gen_player_achievements()),
        ("Bob", gen_player_achievements()),
        ("Charlie", gen_player_achievements()),
        ("Dylan", gen_player_achievements()),
    ]
    show_player_achievements(players)
