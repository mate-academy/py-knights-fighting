from app.knight import Knight
from app.battle_arena import fight


def battle(knights_config: dict) -> dict:

    knights = {
        key: Knight(stats) for key, stats in knights_config.items()
    }

    fight(knights["lancelot"], knights["mordred"])
    fight(knights["arthur"], knights["red_knight"])

    return {
        knight.name: knight.hp for knight in knights.values()
    }
