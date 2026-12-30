from ex1.factory import HealingCreatureFactory, TransformCreatureFactory
from ex1.capabilities import HealCapability, TransformCapability


def demonstrate_healing() -> None:
    """Describe and use both healing creatures."""
    factory = HealingCreatureFactory()
    print("Testing Creature with healing capability")
    for label, creature in (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ):
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, HealCapability):
            print(creature.heal())


def demonstrate_transforming() -> None:
    """Describe, transform, attack, and revert both creatures."""
    factory = TransformCreatureFactory()
    print("\nTesting Creature with transform capability")
    for label, creature in (
        ("base", factory.create_base()),
        ("evolved", factory.create_evolved()),
    ):
        print(f" {label}:")
        print(creature.describe())
        print(creature.attack())
        if isinstance(creature, TransformCapability):
            print(creature.transform())
            print(creature.attack())
            print(creature.revert())


def main() -> None:
    """Demonstrate creatures with separate capabilities."""
    demonstrate_healing()
    demonstrate_transforming()


if __name__ == "__main__":
    main()
