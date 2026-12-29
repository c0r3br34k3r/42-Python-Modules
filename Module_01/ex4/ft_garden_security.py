class SecurePlant:
    """Protect height and age from negative values."""

    def __init__(self, name: str) -> None:
        """Create a plant with zero height and age."""
        self.name = name
        self._height = 0
        self._age = 0

    def set_height(self, height: int) -> None:
        """Set a nonnegative height or report that it was rejected."""
        if height < 0:
            print("Security: Negative height rejected")
            return
        self._height = height
        print(f"Height updated: {height}cm [OK]")

    def set_age(self, age: int) -> None:
        """Set a nonnegative age or report that it was rejected."""
        if age < 0:
            print("Security: Negative age rejected")
            return
        self._age = age
        print(f"Age updated: {age} days [OK]")

    def get_height(self) -> int:
        """Return the protected height."""
        return self._height

    def get_age(self) -> int:
        """Return the protected age."""
        return self._age


if __name__ == "__main__":
    rose = SecurePlant("Rose")
    print("=== Garden Security System ===")
    print(f"Plant created: {rose.name}")
    rose.set_height(25)
    rose.set_age(30)
    print("\nInvalid operation attempted: height -5cm [REJECTED]")
    rose.set_height(-5)
    print("\nInvalid operation attempted: age -1 days [REJECTED]")
    rose.set_age(-1)
    print(
        f"\nCurrent plant: {rose.name} "
        f"({rose.get_height()}cm, {rose.get_age()} days)"
    )
