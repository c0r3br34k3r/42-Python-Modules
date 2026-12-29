class Plant:
    """Represent a regular plant in a managed garden."""

    plant_type = "regular"

    def __init__(self, name: str, height: int) -> None:
        """Initialize a plant with a name and height."""
        self.name = name
        self.height = height

    def grow(self) -> int:
        """Grow the plant by one centimeter and return that growth."""
        self.height += 1
        print(f"{self.name} grew 1cm")
        return 1

    def get_info(self) -> str:
        """Return the plant's current height."""
        return f"{self.name}: {self.height}cm"


class FloweringPlant(Plant):
    """Represent a plant that has flowers and can bloom."""

    plant_type = "flowering"

    def __init__(self, name: str, height: int, color: str) -> None:
        """Initialize a flowering plant with its color."""
        super().__init__(name, height)
        self.color = color
        self.is_blooming = True

    def bloom(self) -> str:
        """Describe the flower's bloom."""
        return f"{self.name} is blooming"

    def get_info(self) -> str:
        """Return the plant's current height and flower details."""
        status = "blooming" if self.is_blooming else "not blooming"
        return f"{self.name}: {self.height}cm, {self.color} flowers ({status})"


class PrizeFlower(FloweringPlant):
    """Represent a flowering plant with prize points."""

    plant_type = "prize"

    def __init__(
        self, name: str, height: int, color: str, points: int
    ) -> None:
        """Initialize a prize flower with its points."""
        super().__init__(name, height, color)
        self.points = points

    def get_info(self) -> str:
        """Return the prize flower's details and points."""
        return f"{super().get_info()}, Prize points: {self.points}"


class GardenManager:
    """Manage plant collections and statistics for multiple gardens."""

    class GardenStats:
        """Calculate summary counts for garden plant collections."""

        @staticmethod
        def count_types(plants: list[Plant]) -> tuple[int, int, int]:
            """Return regular, flowering, and prize flower counts."""
            regular = 0
            flowering = 0
            prize = 0
            for plant in plants:
                if plant.plant_type == "prize":
                    prize += 1
                elif plant.plant_type == "flowering":
                    flowering += 1
                else:
                    regular += 1
            return regular, flowering, prize

        @staticmethod
        def total_height(plants: list[Plant]) -> int:
            """Return the combined height of the garden plants."""
            height = 0
            for plant in plants:
                height += plant.height
            return height

    def __init__(self) -> None:
        """Create an empty garden network."""
        self.gardens: dict[str, list[Plant]] = {}
        self.growth: dict[str, int] = {}
        self.stats = self.GardenStats()

    @classmethod
    def create_garden_network(
        cls, garden_names: list[str]
    ) -> "GardenManager":
        """Create a manager containing each named garden."""
        manager = cls()
        for garden_name in garden_names:
            manager.gardens[garden_name] = []
            manager.growth[garden_name] = 0
        return manager

    @staticmethod
    def validate_height(height: int) -> bool:
        """Return whether a plant height is nonnegative."""
        return height >= 0

    def add_plant(self, garden_name: str, plant: Plant) -> None:
        """Add a plant to a garden, creating the garden when needed."""
        if garden_name not in self.gardens:
            self.gardens[garden_name] = []
            self.growth[garden_name] = 0
        self.gardens[garden_name].append(plant)
        print(f"Added {plant.name} to {garden_name}'s garden")

    def grow_garden(self, garden_name: str) -> None:
        """Grow each plant in the named garden by one centimeter."""
        for plant in self.gardens.get(garden_name, []):
            self.growth[garden_name] += plant.grow()

    def garden_report(self, garden_name: str) -> str:
        """Return the plant list and statistics for one garden."""
        plants = self.gardens.get(garden_name, [])
        regular, flowering, prize = self.stats.count_types(plants)
        lines = [f"=== {garden_name}'s Garden Report ===", "Plants in garden:"]
        for plant in plants:
            lines.append(f"- {plant.get_info()}")
        lines.append(
            f"Plants added: {len(plants)}, Total growth: "
            f"{self.growth.get(garden_name, 0)}cm"
        )
        lines.append(
            f"Plant types: {regular} regular, {flowering} flowering, "
            f"{prize} prize flowers"
        )
        lines.append(f"Total height: {self.stats.total_height(plants)}cm")
        return "\n".join(lines)


if __name__ == "__main__":
    network = GardenManager.create_garden_network(["Alice", "Bob"])
    network.add_plant("Alice", Plant("Oak Tree", 100))
    network.add_plant("Alice", FloweringPlant("Rose", 25, "red"))
    network.add_plant("Alice", PrizeFlower("Sunflower", 50, "yellow", 10))
    network.add_plant("Bob", Plant("Fern", 40))
    print("\nAlice is helping all plants grow...")
    network.grow_garden("Alice")
    print(network.garden_report("Alice"))
    print(network.garden_report("Bob"))
    print(f"Height validation test: {GardenManager.validate_height(0)}")
    print(f"Total gardens managed: {len(network.gardens)}")
