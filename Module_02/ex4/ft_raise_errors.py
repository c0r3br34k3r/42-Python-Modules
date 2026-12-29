def check_plant_health(
    plant_name: str, water_level: int, sunlight_hours: int
) -> str:
    if not plant_name:
        raise ValueError("Plant name cannot be empty!")
    if water_level < 1:
        raise ValueError(f"Water level {water_level} is too low (min 1)")
    if water_level > 10:
        raise ValueError(f"Water level {water_level} is too high (max 10)")
    if sunlight_hours < 2:
        raise ValueError(f"Sunlight hours {sunlight_hours} is too low (min 2)")
    if sunlight_hours > 12:
        raise ValueError(
            f"Sunlight hours {sunlight_hours} is too high (max 12)"
        )
    return f"Plant '{plant_name}' is healthy!"


def test_plant_checks() -> None:
    print("=== Garden Plant Health Checker ===\n")
    cases = [
        ("good values", "tomato", 5, 8),
        ("empty plant name", "", 5, 8),
        ("bad water level", "tomato", 15, 8),
        ("bad sunlight hours", "tomato", 5, 0),
    ]
    for label, name, water, sunlight in cases:
        print(f"Testing {label}...")
        try:
            print(check_plant_health(name, water, sunlight))
        except ValueError as error:
            print(f"Error: {error}")
        print()
    print("All error raising tests completed!")


if __name__ == "__main__":
    test_plant_checks()
