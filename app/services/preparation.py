from typing import Any

from app.models.knight import Knight


def prepare_knight(knight_config: dict[str, Any]) -> Knight:
    protection = sum(
        armour["protection"]
        for armour in knight_config.get("armour", [])
    )

    power = knight_config["power"]
    power += knight_config["weapon"]["power"]

    hp = knight_config["hp"]

    potion = knight_config["potion"]

    if potion is not None:
        effects = potion["effect"]

        hp += effects.get("hp", 0)
        power += effects.get("power", 0)
        protection += effects.get("protection", 0)

    return Knight(
        name=knight_config["name"],
        hp=hp,
        power=power,
        protection=protection,
    )
