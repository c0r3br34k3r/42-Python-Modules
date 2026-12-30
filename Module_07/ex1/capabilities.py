from abc import ABC, abstractmethod


class HealCapability(ABC):
    """Define the healing action available to a creature."""

    @abstractmethod
    def heal(self) -> str:
        """Return a healing action description."""
        raise NotImplementedError


class TransformCapability(ABC):
    """Define persistent transform and revert actions."""

    def __init__(self) -> None:
        """Initialize the transform state."""
        self.is_transformed = False

    @abstractmethod
    def transform(self) -> str:
        """Enter a transformed state."""
        raise NotImplementedError

    @abstractmethod
    def revert(self) -> str:
        """Return to the normal state."""
        raise NotImplementedError
