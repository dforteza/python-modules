def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return (sorted(artifacts, key=lambda x: x["power"], reverse=True))


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    oi = filter(lambda x: x["power"] >= min_power, mages)
    return (list(oi))


def spell_transformer(spells: list[str]) -> list[str]:
    oi = map(lambda x: "* " + x + " *", spells)
    return (list(oi))


def mage_stats(mages: list[dict]) -> dict:
    # Max y min
    max_name = max(mages, key=lambda x: x["power"])
    min_name = min(mages, key=lambda x: x["power"])
    # Total y avg
    mages_power = map(lambda x: x["power"], mages)
    total_power = sum(mages_power)
    avg_power = round(total_power / len(mages), 2)
    return ({"max_power": max_name["power"],
             "min_power": min_name["power"],
             "avg_power": avg_power})


def lambda_spells() -> None:
    artifacts = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
    ]
    spells = ["fireball", "heal", "shield"]

    print("Testing artifact sorter...")
    first, second = artifact_sorter(artifacts)
    print(f"{first['name']} ({first['power']} power) comes before "
          f"{second['name']} ({second['power']} power)")
    print()
    print("Testing spell transformer...")
    print(" ".join(spell_transformer(spells)))
    print()
    print("Testing power filter...")
    mages = [
        {"name": "Alex", "power": 70, "element": "fire"},
        {"name": "Jordan", "power": 45, "element": "water"},
        {"name": "Riley", "power": 88, "element": "earth"},
    ]
    for mage in power_filter(mages, 60):
        print(f"{mage['name']} ({mage['power']} power) passes the filter")
    print()
    print("Testing mage stats...")
    print(mage_stats(mages))


if __name__ == "__main__":
    lambda_spells()
