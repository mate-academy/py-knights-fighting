from __future__ import annotations

from typing import Any


class Knight:
    def __init__(self, name: str, hp: int, power: int) -> None:
        self.name = name
        self.hp = hp
        self.power = power
        self.protection = 0

    @classmethod
    def from_config(cls, config: dict[str, Any]) -> Knight:
        knight = cls(config["name"], config["hp"], config["power"])
        knight._apply_armour(config.get("armour", []))
        knight._apply_weapon(config["weapon"])
        knight._apply_potion(config["potion"])
        return knight

    def _apply_armour(self, armour: list[dict[str, Any]]) -> None:
        self.protection += sum(part["protection"] for part in armour)

    def _apply_weapon(self, weapon: dict[str, Any]) -> None:
        self.power += weapon["power"]

    def _apply_potion(self, potion: dict[str, Any] | None) -> None:
        if potion is None:
            return
        for stat, value in potion["effect"].items():
            setattr(self, stat, getattr(self, stat) + value)

    def take_damage(self, damage: int) -> None:
        self.hp = max(self.hp - damage, 0)
