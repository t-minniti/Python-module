import random

ALL_PLAYERS = [
    "Alice", "bob", "Charlie", "dylan", "Emma", "Gregory", "john", "kevin",
    "Liam"
]


if __name__ == "__main__":
    print("=== Game Data Alchemist ===\n")
    print(f"Initial list of players: {ALL_PLAYERS}\n")

    list_capitalize = [name.capitalize() for name in ALL_PLAYERS]
    print(f"New list with all names capitalized: {list_capitalize}\n")

    upper_list = [name for name in ALL_PLAYERS if name[0].isupper()]
    print(f"New list of capitalized names only: {upper_list}\n")

    scores = {name: random.randint(0, 1000) for name in list_capitalize}
    print(f"Score dict: {scores}")

    score_average = sum(scores.values()) / len(scores)
    print(f"Score average is {round(score_average, 2)}")

    high_scores = {name: score for name, score in scores.items() if score >
                   score_average}
    print(f"High scores: {high_scores}")
