class Plant:
    """Store the features shared by all plant types."""

    def __init__(self, name: str, height: int, age: int) -> None:
        """Initialize the common plant attributes."""
        self.name = name
        self.height = height
        self.age = age


class Flower(Plant):
    """A plant with a flower color and a bloom action."""

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        """Initialize a flower and its color."""
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> str:
        """Describe the flower blooming."""
        return f"{self.name} is blooming beautifully!"


class Tree(Plant):
    """A plant with a trunk diameter and shade action."""

    def __init__(
        self, name: str, height: int, age: int, trunk_diameter: int
    ) -> None:
        """Initialize a tree and its trunk diameter."""
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> str:
        """Describe the shade produced by the tree."""
        return f"{self.name} provides shade"


class Vegetable(Plant):
    """A plant with harvest season and nutritional value."""

    def __init__(
        self,
        name: str,
        height: int,
        age: int,
        harvest_season: str,
        nutritional_value: str,
    ) -> None:
        """Initialize a vegetable and its unique attributes."""
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


if __name__ == "__main__":
    flowers = [
        Flower("Rose", 25, 30, "red"),
        Flower("Tulip", 20, 25, "yellow"),
    ]
    trees = [Tree("Oak", 500, 1825, 50), Tree("Maple", 350, 900, 35)]
    vegetables = [
        Vegetable("Tomato", 80, 90, "summer", "vitamin C"),
        Vegetable("Carrot", 30, 70, "autumn", "vitamin A"),
    ]
    print("=== Garden Plant Types ===")
    for flower in flowers:
        print(
            f"\n{flower.name} (Flower): {flower.height}cm, "
            f"{flower.age} days, {flower.color} color"
        )
        print(flower.bloom())
    for tree in trees:
        print(
            f"\n{tree.name} (Tree): {tree.height}cm, {tree.age} days, "
            f"{tree.trunk_diameter}cm diameter"
        )
        print(tree.produce_shade())
    for vegetable in vegetables:
        print(
            f"\n{vegetable.name} (Vegetable): {vegetable.height}cm, "
            f"{vegetable.age} days, {vegetable.harvest_season} harvest, "
            f"{vegetable.nutritional_value}"
        )
        print(
            f"{vegetable.name} is rich in {vegetable.nutritional_value}"
        )
