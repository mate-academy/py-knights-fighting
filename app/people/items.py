from dataclasses import dataclass

from app.people.potion_effect import Effect


@dataclass
class Armour:
    part: str
    protection: int


@dataclass
class Weapon:
    name: str
    power: int


class Potion:
    def __init__(
            self,
            name: str,
            effect: dict
    ) -> None:
        self.name = name
        self.effect = Effect(
            effect["power"] if "power" in effect else 0,
            effect["hp"] if "hp" in effect else 0,
            effect["protection"] if "protection" in effect else 0,
        )
