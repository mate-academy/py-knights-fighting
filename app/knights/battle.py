from app.knights.knight import Knight


def duel(first: Knight, second: Knight) -> None:
    first_damage = second.power - first.protection
    second_damage = first.power - second.protection
    first.take_damage(first_damage)
    second.take_damage(second_damage)
