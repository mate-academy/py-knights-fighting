class Effect:
    def __init__(self, effect: dict) -> None:
        self.hp = effect["hp"] if "hp" in effect else 0
        self.power = effect["power"] if "power" in effect else 0
        self.protection = (effect["protection"]
                           if "protection" in effect
                           else 0)
