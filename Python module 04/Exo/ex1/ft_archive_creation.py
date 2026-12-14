import sys
from typing import IO


def read_data(name: str) -> str | None:
    print(f"Accessing file '{name}'")
    try:
        file: IO[str] = open(name, "r")
        content: str = file.read()
        file.close()
    except Exception as e:
        print(f"Error opening file '{name}': {e}")
        return None

    print("---\n")
    print(content, end="")
    print("\n---")
    print(f"File '{name}' closed.")
    return content


def transform_data(content: str) -> str:
    result = ""
    for line in content.splitlines():
        result += line + "#\n"

    print("\nTransform data:")
    print("---\n")
    print(result, end="")
    print("\n---")
    return result


def save_data(content: str) -> None:
    try:
        name = input("Enter new file name (or empty): ")
    except EOFError:
        name = ""
    if name == "":
        print("Not saving data.")
        return

    print(f"Saving data to '{name}'")
    try:
        file: IO[str] = open(name, "w")
        file.write(content)
        file.close()
        print(f"Data saved in file '{name}'.")
    except Exception as e:
        print(f"Error opening file '{name}': {e}")
        print("Data not saved.")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
    else:
        print("=== Cyber Archives Recovery & Preservation ===")
        data = read_data(sys.argv[1])
        if data is not None:
            save_data(transform_data(data))
