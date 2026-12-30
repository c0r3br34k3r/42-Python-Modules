from ex0.factory import CreatureFactory
from ex0.creature import Creature

from .creatures import Bloomelle, Morphagon, Shiftling, Sproutling


class HealingCreatureFactory(CreatureFactory):
    """Create the healing creature family."""

    def create_base(self) -> Creature:
        """Create a Sproutling."""
        return Sproutling()

    def create_evolved(self) -> Creature:
        """Create a Bloomelle."""
        return Bloomelle()


class TransformCreatureFactory(CreatureFactory):
    """Create the transforming creature family."""

    def create_base(self) -> Creature:
        """Create a Shiftling."""
        return Shiftling()

    def create_evolved(self) -> Creature:
        """Create a Morphagon."""
        return Morphagon()
