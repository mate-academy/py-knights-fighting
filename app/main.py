from app.models.knight import Knight


def fight(first_knight: Knight, second_knight: Knight) -> None:
    first_knight.take_damage(second_knight.power)
    second_knight.take_damage(first_knight.power)


def battle(knights_config: dict) -> dict[str, int]:
    knights = {
        key: Knight.from_dict(knight_data)
        for key, knight_data in knights_config.items()
    }

    fight(knights["lancelot"], knights["mordred"])
    fight(knights["arthur"], knights["red_knight"])

    return {
        knight.name: knight.hp
        for knight in knights.values()
    }
