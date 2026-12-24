from app.knights import Knight


class Battle:
    def __init__(self, first_knight: Knight, second_knight: Knight) -> None:
        self.first_knight = first_knight
        self.second_knight = second_knight

    def fight(self) -> None:
        self.first_knight.take_damage(self.second_knight.power)
        self.second_knight.take_damage(self.first_knight.power)
