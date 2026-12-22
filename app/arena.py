from app.knight import Knight


class Arena:
    @staticmethod
    def battle(knight_a: Knight, knight_b: Knight) -> None:
        attacks = [
            (knight_a, knight_b),
            (knight_b, knight_a),
        ]

        for attacker, target in attacks:
            attacker.attack(target)
