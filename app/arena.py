from app.knight import Knight


class Arena:
    @staticmethod
    def battle(knight_a: Knight, knight_b: Knight) -> None:
        knight_a.attack(knight_b)
        knight_b.attack(knight_a)
