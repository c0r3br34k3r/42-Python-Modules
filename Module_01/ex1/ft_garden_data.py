class Plant:
    """Store the identifying measurements for one garden plant."""

    def __init__(self, name: str, height: int, age: int) -> None:
        """Create a plant with its name, height, and age."""
        self.name = name
        self.height = height
        self.age = age

    def get_info(self) -> str:
        """Return the plant's registry line."""
        return f"{self.name}: {self.height}cm, {self.age} days old"


if __name__ == "__main__":
    plants = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
    ]
    print("=== Garden Plant Registry ===")
    for plant in plants:
        print(plant.get_info())
