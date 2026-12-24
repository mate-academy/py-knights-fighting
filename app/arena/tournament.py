from app.knights import Knight


def register_knights(knights_config: dict) -> dict[str, Knight]:
    return {name: Knight(name, knights_config) for name in knights_config}


def prepare_for_battle(knights: dict[str, Knight]) -> None:
    for knight in knights.values():
        knight.apply_armour()
        knight.apply_weapon()
        knight.apply_potion()
