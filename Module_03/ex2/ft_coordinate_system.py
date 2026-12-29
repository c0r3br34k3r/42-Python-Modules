import math
import sys


def calc_pos(
    point_a: tuple[int, int, int], point_b: tuple[int, int, int]
) -> float:
    """Return the 3D Euclidean distance between two positions."""
    x_1, y_1, z_1 = point_a
    x_2, y_2, z_2 = point_b
    return math.sqrt(
        (x_2 - x_1) ** 2 + (y_2 - y_1) ** 2 + (z_2 - z_1) ** 2
    )


def parse_coordinates(value: str) -> tuple[int, int, int]:
    """Parse a comma-separated triple of integer coordinates."""
    parts = value.split(",")
    if len(parts) != 3:
        raise ValueError("Coordinates must contain exactly three values")
    return int(parts[0]), int(parts[1]), int(parts[2])


def main() -> None:
    print("=== Game Coordinate System ===\n")
    origin = (0, 0, 0)
    position = (10, 20, 5)
    print(f"Position created: {position}")
    print(
        f"Distance between {origin} and {position}: "
        f"{calc_pos(origin, position):.2f}\n"
    )
    raw_coordinates = sys.argv[1] if len(sys.argv) > 1 else "3,4,0"
    print(f'Parsing coordinates: "{raw_coordinates}"')
    try:
        parsed = parse_coordinates(raw_coordinates)
        print(f"Parsed position: {parsed}")
        distance = calc_pos(origin, parsed)
        print(f"Distance between {origin} and {parsed}: {distance}")
    except ValueError as error:
        print(f"Error parsing coordinates: {error}")
        print(f"Error details - Type: ValueError, Args: ({str(error)!r},)")
        parsed = (3, 4, 0)
    if raw_coordinates != "abc,def,ghi":
        try:
            parse_coordinates("abc,def,ghi")
        except ValueError as error:
            print('\nParsing invalid coordinates: "abc,def,ghi"')
            print(f"Error parsing coordinates: {error}")
            print(
                "Error details - Type: ValueError, "
                f"Args: ({str(error)!r},)"
            )
    x_pos, y_pos, z_pos = parsed
    print("\nUnpacking demonstration:")
    print(f"Player at x={x_pos}, y={y_pos}, z={z_pos}")
    print(f"Coordinates: X={x_pos}, Y={y_pos}, Z={z_pos}")


if __name__ == "__main__":
    main()
