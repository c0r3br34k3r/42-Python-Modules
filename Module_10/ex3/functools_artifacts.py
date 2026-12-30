import functools
import operator
from typing import Any, Callable, cast

Enchantment = Callable[[int, str, str], str]
SpellFunction = Callable[[Any], str]


def spell_reducer(spells: list[int], operation: str) -> int:
    """Reduce spell powers using the selected arithmetic operation."""
    operations: dict[str, Callable[[int, int], int]] = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": max,
        "min": min,
    }
    if not spells:
        return 0
    if operation not in operations:
        raise ValueError(f"Unknown spell reduction operation: {operation}")
    return functools.reduce(operations[operation], spells)


def partial_enchanter(
    base_enchantment: Enchantment,
) -> dict[str, Callable[[str], str]]:
    """Create three enchantments with power 50 and fixed elements."""
    return {
        "fire": functools.partial(base_enchantment, 50, "fire"),
        "water": functools.partial(base_enchantment, 50, "water"),
        "earth": functools.partial(base_enchantment, 50, "earth"),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """Return the nth Fibonacci number using a cached recursion."""
    if n < 2:
        return n
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> SpellFunction:
    """Return a single-dispatch spell function for supported input types."""
    @functools.singledispatch
    def dispatch(value: Any) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def dispatch_int(value: int) -> str:
        return f"Damage spell: {value} damage"

    @dispatch.register(str)
    def dispatch_str(value: str) -> str:
        return f"Enchantment: {value}"

    @dispatch.register(list)
    def dispatch_list(value: list[Any]) -> str:
        return f"Multi-cast: {len(value)} spells"

    return cast(SpellFunction, dispatch)


def main() -> None:
    """Demonstrate reduction, partials, caching, and dispatch."""
    def enchantment(power: int, element: str, target: str) -> str:
        return f"{element} enchantment on {target} with {power} power"

    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer([10, 20, 30, 40], 'add')}")
    print(f"Product: {spell_reducer([10, 20, 30, 40], 'multiply')}")
    print(f"Max: {spell_reducer([10, 20, 30, 40], 'max')}")
    enchanted = partial_enchanter(enchantment)
    print(f"\nPartial enchantment: {enchanted['fire']('sword')}")
    print("\nTesting memoized fibonacci...")
    for index in (0, 1, 10, 15):
        print(f"Fib({index}): {memoized_fibonacci(index)}")
    print("\nTesting spell dispatcher...")
    dispatcher = spell_dispatcher()
    print(dispatcher(42))
    print(dispatcher("fireball"))
    print(dispatcher(["fireball", "heal", "shield"]))
    print(dispatcher(3.14))


if __name__ == "__main__":
    main()
