from typing import Any

from app.config import KNIGHTS
from app.models.knight import Knight
from app.services.combat import fight
from app.services.preparation import prepare_knight


def battle(knights_config: dict[str, dict[str, Any]]) -> dict[str, int]:
    knights: dict[str, Knight] = {}

    for key, knight_config in knights_config.items():
        knights[key] = prepare_knight(knight_config)

    fight(knights["lancelot"], knights["mordred"])
    fight(knights["arthur"], knights["red_knight"])

    return {
        knight.name: knight.hp
        for knight in knights.values()
    }


if __name__ == "__main__":
    print(battle(KNIGHTS))
