from collections.abc import Callable


def mage_counter() -> Callable:
    c = 0

    def counter() -> int:
        nonlocal c
        c += 1
        return (c)

    return (counter)


def spell_accumulator(initial_power: int) -> Callable:
    def accumulator(amount: int) -> int:
        nonlocal initial_power
        initial_power += amount
        return (initial_power)

    return accumulator


def enchantment_factory(enchantment_type: str) -> Callable:

    def enchant(item_name: str) -> str:
        return (f'{enchantment_type} {item_name}')

    return (enchant)


def memory_vault() -> dict[str, Callable]:
    d: dict[str, object] = {}

    def store(key: str, value: object) -> None:
        d[key] = value

    def recall(key: str) -> object:
        return (d.get(key, "Memory not found"))

    return ({"store": store, "recall": recall})


def scope_mysteries() -> None:
    print("Testing mage counter...")
    counter_a = mage_counter()
    counter_b = mage_counter()
    print(f"counter_a call 1: {counter_a()}")
    print(f"counter_a call 2: {counter_a()}")
    print(f"counter_b call 1: {counter_b()}")
    print()

    print("Testing spell accumulator...")
    accumulator = spell_accumulator(100)
    print(f"Base 100, add 20: {accumulator(20)}")
    print(f"Base 100, add 30: {accumulator(30)}")
    print()

    print("Testing enchantment factory...")
    flaming = enchantment_factory("Flaming")
    frozen = enchantment_factory("Frozen")
    print(flaming("Sword"))
    print(frozen("Shield"))
    print()

    print("Testing memory vault...")
    vault = memory_vault()
    # store function
    vault["store"]("secret", 42)
    print("Store 'secret' = 42")
    # recall function
    print(f"Recall 'secret': {vault['recall']('secret')}")
    print(f"Recall 'unknown': {vault['recall']('unknown')}")


if __name__ == "__main__":
    scope_mysteries()
