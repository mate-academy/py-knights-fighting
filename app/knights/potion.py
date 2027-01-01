class Effect:

    def __init__(self,
                 hp: int | None = 0,
                 power: int | None = 0,
                 protection: int | None = 0) -> None:
        self.hp = hp
        self.power = power
        self.protection = protection


class Potion:

    def __init__(self, name: str, effect: Effect | None) -> None:
        self.name = name
        self.effect = effect
