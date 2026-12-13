import sys

def arguments() -> None:
    size = len(sys.argv)
    print("=== Command Quest ===")
    print(f"Program name: {sys.argv[0]}")

    if size <= 1:
        print("No arguments provided!")
        return
    else:
        print(f"Arguments received: {size - 1}")
        for i in range(1, size):
            print(f"Argument {i}: {sys.argv[i]}")
    print(f"Total arguments: {size}\n")


if __name__ == "__main__":
    arguments()
