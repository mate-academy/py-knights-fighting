from app.knight.effect import Effect


class Potion:
    def __init__(self, potion: dict) -> None:
        self.name = potion["name"]
        self.effect = Effect(potion["effect"])
