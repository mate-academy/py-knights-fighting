from app.models.knight import Knight


def fight(first: Knight, second: Knight) -> None:
    first_damage = max(0, second.power - first.protection)
    second_damage = max(0, first.power - second.protection)

    first.take_damage(first_damage)
    second.take_damage(second_damage)
