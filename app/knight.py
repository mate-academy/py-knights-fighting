def prepare_knight(knight: dict) -> None:
    knight["protection"] = sum(
        item["protection"] for item in knight["armour"]
    )
    knight["power"] += knight["weapon"]["power"]
    if knight["potion"]:
        effect = knight["potion"]["effect"]
        knight["power"] += effect.get("power", 0)
        knight["hp"] += effect.get("hp", 0)
        knight["protection"] += effect.get("protection", 0)


def fight_pair(first: dict, second: dict) -> None:
    first["hp"] -= second["power"] - first["protection"]
    second["hp"] -= first["power"] - second["protection"]
    first["hp"] = max(0, first["hp"])
    second["hp"] = max(0, second["hp"])
