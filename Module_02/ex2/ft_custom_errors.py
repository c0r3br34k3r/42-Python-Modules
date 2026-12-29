class GardenError(Exception):
    """Base exception for garden-related problems."""


class PlantError(GardenError):
    """Exception for plant-related problems."""


class WaterError(GardenError):
    """Exception for watering-related problems."""


def raise_plant_error() -> None:
    """Raise a plant-specific garden error."""
    raise PlantError("The tomato plant is wilting!")


def raise_water_error() -> None:
    """Raise a watering-specific garden error."""
    raise WaterError("Not enough water in the tank!")


def test_custom_errors() -> None:
    """Demonstrate specific catches and the common base catch."""
    print("=== Custom Garden Errors Demo ===\n")
    for error_function in (raise_plant_error, raise_water_error):
        print(f"Testing {error_function.__name__.replace('raise_', '')}...")
        try:
            error_function()
        except PlantError as error:
            print(f"Caught PlantError: {error}")
        except WaterError as error:
            print(f"Caught WaterError: {error}")
    print("\nTesting catching all garden errors...")
    for error_function in [raise_plant_error, raise_water_error]:
        try:
            error_function()
        except GardenError as error:
            print(f"Caught a garden error: {error}")
    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
