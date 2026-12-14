from __future__ import annotations


class Knight:
    def __init__(
            self,
            name: str,
            power: int,
            hp: int,
            protection: int = 0
    ) -> None:
        self.name = name
        self.power = power
        self.hp = hp
        self.protection = protection

    @classmethod
    def from_config(cls, knight_config: dict) -> Knight:
        knight = cls(
            name=knight_config["name"],
            power=knight_config["power"],
            hp=knight_config["hp"],
        )
        knight.put_on_armour(knight_config["armour"])
        knight.take_weapon(knight_config["weapon"])
        knight.drink_potion(knight_config["potion"])
        return knight

    def put_on_armour(self, armour: list[dict]) -> None:
        self.protection += sum(part["protection"] for part in armour)

    def take_weapon(self, weapon: dict) -> None:
        self.power += weapon["power"]

    def drink_potion(self, potion: dict | None) -> None:
        if potion is None:
            return
        for stat, change in potion["effect"].items():
            setattr(self, stat, getattr(self, stat) + change)
        self._clamp_hp()

    def take_hit(self, opponent_power: int) -> None:
        self.hp -= opponent_power - self.protection
        self._clamp_hp()

    def _clamp_hp(self) -> None:
        self.hp = max(self.hp, 0)

    @property
    def is_defeated(self) -> bool:
        return self.hp <= 0
