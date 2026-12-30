from abc import ABC, abstractmethod

from ex0.creature import Creature
from ex1.capabilities import HealCapability, TransformCapability


class InvalidStrategyError(Exception):
    """Raised when a creature cannot use a selected battle strategy."""


class BattleStrategy(ABC):
    """Define battle behavior and its creature compatibility check."""

    @abstractmethod
    def is_valid(self, creature: Creature) -> bool:
        """Return whether the creature supports this strategy."""
        raise NotImplementedError

    @abstractmethod
    def act(self, creature: Creature) -> list[str]:
        """Perform this strategy's actions for a creature."""
        raise NotImplementedError

    def _check_valid(self, creature: Creature) -> None:
        """Raise a clear exception for an unsupported creature."""
        if not self.is_valid(creature):
            raise InvalidStrategyError(
                f"Invalid Creature '{creature.name}' for this "
                f"{self.__class__.__name__.replace('Strategy', '').lower()} "
                "strategy"
            )


class NormalStrategy(BattleStrategy):
    """Use a creature's ordinary attack."""

    def is_valid(self, creature: Creature) -> bool:
        """Every creature can use the normal strategy."""
        return True

    def act(self, creature: Creature) -> list[str]:
        """Perform the creature's attack."""
        self._check_valid(creature)
        return [creature.attack()]


class AggressiveStrategy(BattleStrategy):
    """Transform, attack, and revert a transforming creature."""

    def is_valid(self, creature: Creature) -> bool:
        """Return whether the creature has transform capability."""
        return isinstance(creature, TransformCapability)

    def act(self, creature: Creature) -> list[str]:
        """Perform the transforming battle sequence."""
        self._check_valid(creature)
        if not isinstance(creature, TransformCapability):
            raise InvalidStrategyError(f"Invalid Creature '{creature.name}'")
        return [creature.transform(), creature.attack(), creature.revert()]


class DefensiveStrategy(BattleStrategy):
    """Attack and heal a creature with healing capability."""

    def is_valid(self, creature: Creature) -> bool:
        """Return whether the creature has healing capability."""
        return isinstance(creature, HealCapability)

    def act(self, creature: Creature) -> list[str]:
        """Perform the attack and healing sequence."""
        self._check_valid(creature)
        if not isinstance(creature, HealCapability):
            raise InvalidStrategyError(f"Invalid Creature '{creature.name}'")
        return [creature.attack(), creature.heal()]
