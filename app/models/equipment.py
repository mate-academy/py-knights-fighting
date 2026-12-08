from dataclasses import dataclass


@dataclass(frozen=True)
class Weapon:
    name: str
    power: int


@dataclass(frozen=True)
class ArmourPart:
    part: str
    protection: int


@dataclass(frozen=True)
class Potion:
    name: str
    effect: dict[str, int]
