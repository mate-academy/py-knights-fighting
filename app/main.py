from app.services.battle import fight
from app.services.knight_factory import (
    KnightConfig,
    create_knight,
)
from app.services.preparation import prepare_knight


def battle(knights_config: dict[str, KnightConfig]) -> dict[str, int]:
    knights = {
        key: create_knight(config)
        for key, config in knights_config.items()
    }

    for knight in knights.values():
        prepare_knight(knight)

    fight(knights["lancelot"], knights["mordred"])
    fight(knights["arthur"], knights["red_knight"])

    return {
        knight.name: knight.hp
        for knight in knights.values()
    }
