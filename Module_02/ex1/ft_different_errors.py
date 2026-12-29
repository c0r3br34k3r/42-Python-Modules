def garden_operations() -> None:
    print("Testing ValueError...")
    try:
        int("abc")
    except ValueError as error:
        print(f"Caught ValueError: {error}")

    print("\nTesting ZeroDivisionError...")
    try:
        _ = 10 / 0
    except ZeroDivisionError as error:
        print(f"Caught ZeroDivisionError: {error}")

    print("\nTesting FileNotFoundError...")
    try:
        open("missing.txt", "r").close()
    except FileNotFoundError:
        print("Caught FileNotFoundError: No such file 'missing.txt'")

    print("\nTesting KeyError...")
    try:
        plants: dict[str, str] = {}
        _ = plants["missing_plant"]
    except KeyError as error:
        print(f"Caught KeyError: {error}")

    print("\nTesting multiple errors together...")
    try:
        int("bad")
    except (ValueError, ZeroDivisionError):
        print("Caught an error, but program continues!")


def test_error_types() -> None:
    print("=== Garden Error Types Demo ===\n")
    garden_operations()
    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()
