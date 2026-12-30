from abc import ABC, abstractmethod

from .creature import Aquabub, Creature, Flameling, Pyrodon, Torragon


class CreatureFactory(ABC):
    """Define a factory for a creature family."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Create the base creature in the family."""
        raise NotImplementedError

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Create the evolved creature in the family."""
        raise NotImplementedError


class FlameFactory(CreatureFactory):
    """Create the fire creature family."""

    def create_base(self) -> Creature:
        """Create a Flameling."""
        return Flameling()

    def create_evolved(self) -> Creature:
        """Create a Pyrodon."""
        return Pyrodon()


class AquaFactory(CreatureFactory):
    """Create the water creature family."""

    def create_base(self) -> Creature:
        """Create an Aquabub."""
        return Aquabub()

    def create_evolved(self) -> Creature:
        """Create a Torragon."""
        return Torragon()
