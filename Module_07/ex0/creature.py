from abc import ABC, abstractmethod


class Creature(ABC):
    """Define a creature name, type, description, and attack interface."""

    def __init__(self, name: str, creature_type: str) -> None:
        """Initialize a creature's identifying values."""
        self.name = name
        self.creature_type = creature_type

    def describe(self) -> str:
        """Return the standard creature description."""
        return f"{self.name} is a {self.creature_type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        """Return the creature's attack message."""
        raise NotImplementedError


class Flameling(Creature):
    """A base fire creature."""

    def __init__(self) -> None:
        """Create a Flameling."""
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        """Return Flameling's attack message."""
        return "Flameling uses Ember!"


class Pyrodon(Creature):
    """An evolved fire and flying creature."""

    def __init__(self) -> None:
        """Create a Pyrodon."""
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        """Return Pyrodon's attack message."""
        return "Pyrodon uses Flamethrower!"


class Aquabub(Creature):
    """A base water creature."""

    def __init__(self) -> None:
        """Create an Aquabub."""
        super().__init__("Aquabub", "Water")

    def attack(self) -> str:
        """Return Aquabub's attack message."""
        return "Aquabub uses Water Gun!"


class Torragon(Creature):
    """An evolved water creature."""

    def __init__(self) -> None:
        """Create a Torragon."""
        super().__init__("Torragon", "Water")

    def attack(self) -> str:
        """Return Torragon's attack message."""
        return "Torragon uses Hydro Pump!"
