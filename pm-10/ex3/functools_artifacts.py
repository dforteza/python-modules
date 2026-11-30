from collections.abc import Callable
from functools import lru_cache, partial, reduce, singledispatch
from operator import add, mul
from typing import Any


# === FUNCTIONS ===
def spell_reducer(spells: list[int], operation: str) -> int:
    operations: dict[str, Callable[[int, int], int]] = {
        "add": add, "multiply": mul, "max": max, "min": min}

    if not spells:
        return (0)

    if operation not in operations:
        raise ValueError(f"Unknown operation: {operation}")

    return (reduce(operations[operation], spells))


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    # Partial functions
    fire = partial(base_enchantment, power=50, element="fire")
    ice = partial(base_enchantment, power=50, element="ice")
    lightning = partial(base_enchantment, power=50, element="lightning")

    # Dict with val. partial functions
    return ({"fire": fire, "ice": ice, "lightning": lightning})


@lru_cache
def memoized_fibonacci(n: int) -> int:
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        return (memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2))


def spell_dispatcher() -> Callable[[Any], str]:

    @singledispatch
    def cast(spell: Any) -> str:
        return ("Unknown spell type")

    @cast.register
    def _(spell: int) -> str:
        return (f"Damage spell: {spell} damage")

    @cast.register
    def _(spell: str) -> str:
        return (f"Enchantment: {spell}")

    @cast.register
    def _(spell: list) -> str:
        return (f"Multi-cast: {len(spell)} spells")

    return (cast)

# === MAIN ===


def enchant(power: int, element: str, target: str) -> str:
    return (f"{target} enchanted with {element} ({power} power)")


def functools_artifacts() -> None:
    print("Testing spell reducer...")
    spells = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print(f"Empty list: {spell_reducer([], 'add')}")
    try:
        spell_reducer(spells, "divide")
    except ValueError as error:
        print(f"Error: {error}")
    print()

    print("Testing partial enchanter...")
    enchantments = partial_enchanter(enchant)
    print(enchantments["fire"](target="Sword"))
    print(enchantments["ice"](target="Shield"))
    print(enchantments["lightning"](target="Bow"))
    print()

    print("Testing memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")
    print(f"Cache info: {memoized_fibonacci.cache_info()}")
    memoized_fibonacci.cache_clear()
    print(f"Cache after clear: {memoized_fibonacci.cache_info()}")
    print()

    print("Testing spell dispatcher...")
    cast = spell_dispatcher()
    print(cast(42))
    print(cast("fireball"))
    print(cast(["fireball", "icebolt", "lightning"]))
    print(cast(3.14))


if __name__ == "__main__":
    functools_artifacts()
