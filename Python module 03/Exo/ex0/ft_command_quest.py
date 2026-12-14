import sys


def arguments() -> None:
    size = len(sys.argv)
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")

    if size <= 1:
        print("No arguments provided!")
    else:
        print(f"Arguments received: {size - 1}")
        i = 1
        for arg in sys.argv[1:]:
            print(f"Argument {i}: {arg}")
            i += 1
    print(f"Total arguments: {size}\n")


if __name__ == "__main__":
    arguments()
