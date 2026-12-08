from app.config.knights_data import KNIGHTS
from app.models.knight import Knight
from app.services.arena import BattleArena


def battle(knights_config: dict = KNIGHTS) -> dict[str, int]:
    lancelot = Knight.from_dict(knights_config["lancelot"])
    mordred = Knight.from_dict(knights_config["mordred"])
    arthur = Knight.from_dict(knights_config["arthur"])
    red_knight = Knight.from_dict(knights_config["red_knight"])

    arena = BattleArena()
    return arena.run_tournament([
        (lancelot, mordred),
        (arthur, red_knight),
    ])


if __name__ == "__main__":
    print(battle())
