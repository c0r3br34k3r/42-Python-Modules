from typing import Callable


def mage_counter() -> Callable[[], int]:
    """Return an independent closure that counts its calls."""
    count = 0

    def next_count() -> int:
        nonlocal count
        count += 1
        return count

    return next_count


def spell_accumulator(initial_power: int) -> Callable[[int], int]:
    """Return a closure that accumulates added spell power."""
    total = initial_power

    def add_power(amount: int) -> int:
        nonlocal total
        total += amount
        return total

    return add_power


def enchantment_factory(enchantment_type: str) -> Callable[[str], str]:
    """Return a function that adds one enchantment to an item name."""
    def enchant(item_name: str) -> str:
        return f"{enchantment_type} {item_name}"

    return enchant


def memory_vault() -> dict[str, Callable[..., object]]:
    """Return store and recall closures over private memory."""
    memories: dict[str, object] = {}

    def store(key: str, value: object) -> None:
        memories[key] = value

    def recall(key: str) -> object:
        return memories.get(key, "Memory not found")

    return {"store": store, "recall": recall}


def main() -> None:
    """Demonstrate independent counters and stateful closures."""
    counter_a = mage_counter()
    counter_b = mage_counter()
    print("Testing mage counter...")
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")
    accumulator = spell_accumulator(100)
    print("\nTesting spell accumulator...")
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")
    print("\nTesting enchantment factory...")
    print(enchantment_factory("Flaming")("Sword"))
    print(enchantment_factory("Frozen")("Shield"))
    vault = memory_vault()
    vault["store"]("secret", 42)
    print("\nTesting memory vault...")
    print("Store 'secret' = 42")
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    main()
