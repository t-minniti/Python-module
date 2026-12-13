def input_temperature(temp_str: str) -> int:
    nb = int(temp_str)
    return nb


def test_temperature() -> None:
    for temp in ["25", "abc"]:
        try:
            nb = input_temperature(temp)
            print(f"Input data is '{temp}'")
            print(f"Temperature is now {nb}°C\n")
        except ValueError as e:
            print(f"Input data is '{temp}'")
            print(f"Caught input_temperature error: {e}\n")


if __name__ == "__main__":

    print("=== Garden Temperature ===\n")
    test_temperature()
    print("All tests completed - program didn't crash!")
