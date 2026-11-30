from app.Knights.knights import Knight


def prepare(knights: list[Knight]) -> None:
    for knight in knights:
        knight.prepare()


def fight(
    first_knight: Knight,
    second_knight: Knight,
) -> tuple[Knight, Knight]:
    damage_to_first = second_knight.power - first_knight.protection
    damage_to_second = first_knight.power - second_knight.protection
    first_knight.hp = max(0, first_knight.hp - damage_to_first)
    second_knight.hp = max(0, second_knight.hp - damage_to_second)
    return first_knight, second_knight


def battle(knights_config: dict) -> dict:
    knights = {
        key: Knight(**data)
        for key, data in knights_config.items()
    }
    prepare(list(knights.values()))
    fight(knights["lancelot"], knights["mordred"])
    fight(knights["arthur"], knights["red_knight"])
    return {knight.name: knight.hp for knight in knights.values()}
