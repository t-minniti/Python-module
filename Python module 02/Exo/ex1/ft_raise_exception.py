def input_temperature(temp_str: str) -> int:
    nb = int(temp_str)
    if nb < 0:
        raise ValueError(f"{nb}°C is too cold for plants (min 0°C)")
    elif nb > 40:
        raise ValueError(f"{nb}°C is too hot for plants (max 40°C)")
    return nb


def test_temperature() -> None:
    for temp in ["25", "abc", "100", "-50"]:
        try:
            nb = input_temperature(temp)
            print(f"Input data is '{temp}'")
            print(f"Temperature is now {nb}°C\n")
        except ValueError as e:
            print(f"Input data is '{temp}'")
            print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":

    print("=== Garden Temperature Checker ===\n")
    test_temperature()
    print("All tests completed - program didn't crash!")
