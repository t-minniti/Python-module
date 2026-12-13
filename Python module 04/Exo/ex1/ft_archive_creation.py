import sys
from typing import IO

def read_data():
    print(f"Accessing file '{sys.argv[1]}'")
    try:
        file: IO[str] = open(sys.argv[1], "r")
        content: str = file.read()
        file.close()

        print("---\n")
        print(f"{content}", end="")
        print("\n---")
        print(f"File '{sys.argv[1]}' closed.")
    except Exception as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")

def transform_data():
    try:
        print("\nTransform data:")
        file: IO[str] = open(sys.argv[1], "r")
        content: str = file.readlines()
        file.close()

        for i in range(len(content)):
            content[i] = content[i].rstrip("\n") + "#\n"

        print("---\n")
        print("".join(content), end="")
        print("\n---")

        file_name = input("Enter new file name (or empty): ")
        if file_name == "":
            print("Not saving data.")
            sys.exit(1)
        else:
            print(f"Saving data to '{file_name}'")
            print(f"Data saved in file '{file_name}'.")

        if file_name:
            new_file = open(file_name, "w")
            for line in content:
                new_file.write(line)
            new_file.close()

    except Exception as e:
        print(f"Error opening file '{sys.argv[1]}': {e}")

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
        sys.exit(1)

    print("=== Cyber Archives Recovery & Preservation ===")
    read_data()
    transform_data()
