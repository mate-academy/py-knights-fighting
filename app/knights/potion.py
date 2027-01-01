class Effect:

    def __init__(self,
                 hp: int,
                 power: int,
                 protection: int | None = None) -> None:
        self.hp = hp
        self.power = power
        self.protection = protection


class Potion:

    def __init__(self, name: str, effect: Effect | None) -> None:
        self.name = name
        self.effect = effect
