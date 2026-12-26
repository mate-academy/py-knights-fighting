from dataclasses import dataclass


@dataclass
class Knight:
    name: str
    hp: int
    power: int
    protection: int = 0

    def take_damage(self, damage: int) -> None:
        self.hp = max(0, self.hp - damage)
