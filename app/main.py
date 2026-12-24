from app.battle.arena import duel
from app.knights.config import KNIGHTS
from app.knights.knight import Knight


def battle(knights_config: dict) -> dict[str, int]:
    knights = {
        key: Knight(**data)
        for key, data in knights_config.items()
    }

    duel(knights["lancelot"], knights["mordred"])
    duel(knights["arthur"], knights["red_knight"])

    return {knight.name: knight.hp for knight in knights.values()}


if __name__ == "__main__":
    print(battle(KNIGHTS))
