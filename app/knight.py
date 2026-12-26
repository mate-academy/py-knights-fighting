def prepare_knight(knight: dict) -> None:
    potion = knight["potion"]
    if potion:
        knight["hp"] += potion.get("hp", 0)
        knight["power"] += potion.get("power", 0)
    knight["defence"] = sum(
        item["defence"] for item in knight["armour"]
    )
    if potion:
        knight["defence"] += potion.get("defence", 0)
    knight["attack"] = knight["power"] + knight["weapon"]["attack"]


def fight(attacker: dict, defender: dict) -> None:
    damage = attacker["attack"] - defender["defence"]
    if damage > 0:
        defender["hp"] = max(0, defender["hp"] - damage)
