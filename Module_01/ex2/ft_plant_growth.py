class Plant:
    """Represent a plant that can grow and age."""

    def __init__(self, name: str, height: int, age: int) -> None:
        """Initialize the plant's current state."""
        self.name = name
        self.height = height
        self.age_days = age

    def grow(self) -> None:
        """Increase the plant height by one centimeter."""
        self.height += 1

    def age(self) -> None:
        """Increase the plant age by one day."""
        self.age_days += 1

    def get_info(self) -> str:
        """Return the current plant status."""
        return f"{self.name}: {self.height}cm, {self.age_days} days old"


if __name__ == "__main__":
    plants = [Plant("Rose", 25, 30), Plant("Sunflower", 80, 45)]
    print("=== Day 1 ===")
    for plant in plants:
        print(plant.get_info())
    for _ in range(6):
        for plant in plants:
            plant.grow()
            plant.age()
    print("=== Day 7 ===")
    for plant in plants:
        print(plant.get_info())
    print("Growth this week: +6cm")
