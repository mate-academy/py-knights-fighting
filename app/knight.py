from dataclasses import dataclass
from typing import Self


@dataclass
class Knight:
    """A knight with all equipment and potion effects already applied."""

    name: str
    hp: int
    power: int
    protection: int = 0

    @classmethod
    def from_config(cls, config: dict) -> Self:
        """Prepare a knight for battle without changing the config."""
        knight = cls(
            name=config["name"],
            hp=config["hp"],
            power=config["power"] + config["weapon"]["power"],
            protection=sum(part["protection"] for part in config["armour"]),
        )
        if config["potion"] is not None:
            knight.drink(config["potion"]["effect"])
        return knight

    def drink(self, effect: dict[str, int]) -> None:
        for stat in ("hp", "power", "protection"):
            setattr(self, stat, getattr(self, stat) + effect.get(stat, 0))

    def take_hit(self, opponent_power: int) -> None:
        self.hp = max(self.hp - (opponent_power - self.protection), 0)
