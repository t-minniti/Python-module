def garden_operations(operation_number):
    if operation_number == 0:
        nb = int("abc")
        return nb
    elif operation_number == 1:
        nb = 1 / 0
        return nb
    elif operation_number == 2:
        open("/blobloblo")
    elif operation_number == 3:
        nb = "hello" + 42
        return nb
    return


def test_error_types():
    i = 0
    for temp in [0, 1, 2, 3, 4]:
        print(f"Testing operation {i}...")
        i += 1
        try:
            garden_operations(temp)
            print("Operation completed successfully")

        except ValueError as e:
            print(f"Caught ValueError: {e}")

        except ZeroDivisionError as e:
            print(f"Caught ZeroDivisionError: {e}")

        except FileNotFoundError as e:
            print(f"Caught FileNotFoundError: {e}")

        except TypeError as e:
            print(f"Caught TypeError: {e}")


if __name__ == "__main__":

    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("\nAll error types tested successfully!")
