import typing
import random

ALL_PLAYERS = [
    "bob", "alice", "dylan", "charlie"
]

ALL_ACTIONS = [
    "run", "eat", "sleep", "grab", "move", "climb", "swim", "release", "use"
]


def gen_event() -> typing.Generator[tuple[str, str], None, None]:
    while True:
        name = random.choice(ALL_PLAYERS)
        action = random.choice(ALL_ACTIONS)
        yield (name, action)


def consume_event(
    event_list: list[tuple[str, str]]
) -> typing.Generator[tuple[str, str], None, None]:
    while event_list:
        event = random.choice(event_list)
        event_list.remove(event)
        yield event


if __name__ == "__main__":
    print("=== Game Data Stream Processor ===")
    gen = gen_event()
    for i in range(1000):
        event = next(gen)
        print(f"Event {i}: Player {event[0]} did action {event[1]}")

    event_list: list[tuple[str, str]] = []
    for i in range(10):
        event_list.append(next(gen))
    print(f"Built list of 10 events: {event_list}")

    for event in consume_event(event_list):
        print(f"Got event from list: {event}")
        print(f"Remains in list: {event_list}")
