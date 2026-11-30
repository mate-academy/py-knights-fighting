from app.knights.knight import Knight


def duel(first: Knight, second: Knight) -> None:
    first_damage = max(second.power - first.protection, 0)
    second_damage = max(first.power - second.protection, 0)
    first.take_damage(first_damage)
    second.take_damage(second_damage)
