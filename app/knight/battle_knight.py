from copy import deepcopy


def _apply_modifier(knight: dict, key: str) -> None:
    modifier = knight.get(key)
    if modifier is None:
        return

    effect = modifier.get("effect", {})
    for stat in ("power", "protection", "hp"):
        if stat in effect:
            knight[stat] += effect[stat]


def _prepare_knight(knight: dict) -> None:
    knight["protection"] = sum(
        part["protection"] for part in knight.get("armour", [])
    )
    knight["power"] += knight["weapon"]["power"]
    _apply_modifier(knight, "potion")
    _apply_modifier(knight, "magic")


def _fight_pair(first: dict, second: dict) -> None:
    first["hp"] -= second["power"] - first["protection"]
    second["hp"] -= first["power"] - second["protection"]

    if first["hp"] <= 0:
        first["hp"] = 0
    if second["hp"] <= 0:
        second["hp"] = 0


def battle(knights_config: dict) -> dict:
    config = deepcopy(knights_config)

    for knight in config.values():
        _prepare_knight(knight)

    _fight_pair(config["lancelot"], config["mordred"])
    _fight_pair(config["arthur"], config["red_knight"])

    return {
        knight["name"]: knight["hp"]
        for knight in config.values()
    }
