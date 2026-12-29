class GardenError(Exception):
    """Base exception for garden management failures."""


class PlantError(GardenError):
    """Exception for invalid plant operations."""


class WaterError(GardenError):
    """Exception for watering failures."""


class GardenManager:
    """Add plants, water them, and check their health."""

    def __init__(self) -> None:
        """Create an empty garden registry."""
        self.plants: list[str] = []

    def add_plant(self, plant_name: str) -> None:
        """Add a named plant unless its name is empty."""
        if not plant_name:
            raise PlantError("Plant name cannot be empty!")
        self.plants.append(plant_name)
        print(f"Added {plant_name} successfully")

    def water_plants(self) -> None:
        """Water every registered plant and always close the system."""
        print("Opening watering system")
        try:
            for plant_name in self.plants:
                print(f"Watering {plant_name} - success")
        finally:
            print("Closing watering system (cleanup)")

    def check_plant_health(
        self, plant_name: str, water_level: int, sunlight_hours: int
    ) -> str:
        """Validate care values for a registered plant."""
        if plant_name not in self.plants:
            raise PlantError(f"Unknown plant: {plant_name}")
        if water_level < 1 or water_level > 10:
            raise WaterError(
                f"Water level {water_level} is outside the allowed range 1-10"
            )
        if sunlight_hours < 2 or sunlight_hours > 12:
            raise PlantError(
                f"Sunlight hours {sunlight_hours} are outside "
                "the allowed range 2-12"
            )
        return (
            f"{plant_name}: healthy (water: {water_level}, "
            f"sun: {sunlight_hours})"
        )


def test_garden_management() -> None:
    print("=== Garden Management System ===\n")
    manager = GardenManager()
    print("Adding plants to garden...")
    for plant_name in ["tomato", "lettuce", ""]:
        try:
            manager.add_plant(plant_name)
        except PlantError as error:
            print(f"Error adding plant: {error}")
    print("\nWatering plants...")
    manager.water_plants()
    print("\nChecking plant health...")
    for plant_name, water, sunlight in [
        ("tomato", 5, 8),
        ("lettuce", 15, 7),
    ]:
        try:
            print(manager.check_plant_health(plant_name, water, sunlight))
        except GardenError as error:
            print(f"Error checking {plant_name}: {error}")
    print("\nTesting error recovery...")
    try:
        raise WaterError("Not enough water in tank")
    except GardenError as error:
        print(f"Caught GardenError: {error}")
    print("System recovered and continuing...")
    print("\nGarden management system test complete!")


if __name__ == "__main__":
    test_garden_management()
