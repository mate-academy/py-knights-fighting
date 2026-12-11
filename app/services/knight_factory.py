from typing import TypedDict
from app.models.armour import Armour
from app.models.knight import Knight
from app.models.potion import Potion
from app.models.weapon import Weapon


class ArmourConfig(TypedDict):
    part: str
    protection: int


class WeaponConfig(TypedDict):
    name: str
    power: int


class PotionConfig(TypedDict):
    name: str
    effect: dict[str, int]


class KnightConfig(TypedDict):
    name: str
    power: int
    hp: int
    armour: list[ArmourConfig]
    weapon: WeaponConfig
    potion: PotionConfig | None


def create_knight(config: KnightConfig) -> Knight:
    armour = [
        Armour(
            part=item["part"],
            protection=item["protection"],
        )
        for item in config["armour"]
    ]

    weapon = Weapon(
        name=config["weapon"]["name"],
        power=config["weapon"]["power"],
    )

    potion_config = config["potion"]

    potion = (
        Potion(
            name=potion_config["name"],
            effect=potion_config["effect"],
        )
        if potion_config is not None
        else None
    )

    return Knight(
        name=config["name"],
        power=config["power"],
        hp=config["hp"],
        weapon=weapon,
        armour=armour,
        potion=potion,
    )
