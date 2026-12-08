from __future__ import annotations

from app.models.equipment import ArmourPart, Potion, Weapon


class Knight:
    def __init__(
        self,
        name: str,
        power: int,
        hp: int,
        weapon: Weapon,
        armour: list[ArmourPart] | None = None,
        potion: Potion | None = None,
    ) -> None:
        self.name = name
        self.base_power = power
        self.base_hp = hp
        self.weapon = weapon
        self.armour = armour or []
        self.potion = potion

        self.hp = 0
        self.power = 0
        self.protection = 0
        self.prepare_for_battle()

    def prepare_for_battle(self) -> None:
        total_protection = sum(part.protection for part in self.armour)
        total_power = self.base_power + self.weapon.power
        total_hp = self.base_hp

        if self.potion is not None:
            total_hp += self.potion.effect.get("hp", 0)
            total_power += self.potion.effect.get("power", 0)
            total_protection += self.potion.effect.get("protection", 0)

        self.hp = total_hp
        self.power = total_power
        self.protection = total_protection

    def take_damage(self, opponent_power: int) -> None:
        damage = opponent_power - self.protection
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0

    @classmethod
    def from_dict(cls, data: dict) -> Knight:
        weapon = Weapon(
            name=data["weapon"]["name"],
            power=data["weapon"]["power"],
        )
        armour = [
            ArmourPart(part=item["part"], protection=item["protection"])
            for item in data.get("armour", [])
        ]
        potion_data = data.get("potion")
        potion = (
            Potion(name=potion_data["name"], effect=potion_data["effect"])
            if potion_data is not None
            else None
        )
        return cls(
            name=data["name"],
            power=data["power"],
            hp=data["hp"],
            weapon=weapon,
            armour=armour,
            potion=potion,
        )
