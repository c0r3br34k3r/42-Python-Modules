from ex0.creature import Creature

from .capabilities import HealCapability, TransformCapability


class Sproutling(Creature, HealCapability):
    """A grass creature with a healing capability."""

    def __init__(self) -> None:
        """Create a Sproutling."""
        Creature.__init__(self, "Sproutling", "Grass")

    def attack(self) -> str:
        """Return Sproutling's attack message."""
        return "Sproutling uses Vine Whip!"

    def heal(self) -> str:
        """Return Sproutling's healing message."""
        return "Sproutling heals itself for a small amount"


class Bloomelle(Creature, HealCapability):
    """An evolved grass creature with a healing capability."""

    def __init__(self) -> None:
        """Create a Bloomelle."""
        Creature.__init__(self, "Bloomelle", "Grass/Fairy")

    def attack(self) -> str:
        """Return Bloomelle's attack message."""
        return "Bloomelle uses Petal Dance!"

    def heal(self) -> str:
        """Return Bloomelle's healing message."""
        return "Bloomelle heals itself and others for a large amount"


class Shiftling(Creature, TransformCapability):
    """A normal creature that can shift form."""

    def __init__(self) -> None:
        """Create a Shiftling in its normal form."""
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """Return the attack for the current form."""
        if self.is_transformed:
            return "Shiftling performs a boosted strike!"
        return "Shiftling attacks normally."

    def transform(self) -> str:
        """Shift into a sharper form."""
        self.is_transformed = True
        return "Shiftling shifts into a sharper form!"

    def revert(self) -> str:
        """Return to normal form."""
        self.is_transformed = False
        return "Shiftling returns to normal."


class Morphagon(Creature, TransformCapability):
    """An evolved creature that can morph into a battle form."""

    def __init__(self) -> None:
        """Create a Morphagon in its normal form."""
        Creature.__init__(self, "Morphagon", "Normal/Dragon")
        TransformCapability.__init__(self)

    def attack(self) -> str:
        """Return the attack for the current form."""
        if self.is_transformed:
            return "Morphagon unleashes a devastating morph strike!"
        return "Morphagon attacks normally."

    def transform(self) -> str:
        """Morph into a dragonic battle form."""
        self.is_transformed = True
        return "Morphagon morphs into a dragonic battle form!"

    def revert(self) -> str:
        """Stabilize and return to normal form."""
        self.is_transformed = False
        return "Morphagon stabilizes its form."
