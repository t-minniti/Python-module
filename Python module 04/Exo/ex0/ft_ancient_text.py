import sys
from typing import IO

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: ft_ancient_text.py <file>")
    else:
        print("=== Cyber Archives Recovery ===")
        print(f"Accessing file '{sys.argv[1]}'")
        try:
            file: IO[str] = open(sys.argv[1], "r")
            content: str = file.read()
            file.close()
            print("---\n")
            print(content, end="")
            print("\n---")
            print(f"File '{sys.argv[1]}' closed.")
        except Exception as e:
            print(f"Error opening file '{sys.argv[1]}': {e}")
