from app.battle.battle import Battle
from app.preparation.knight_prepare import KnightPrepare


def battle(knights: dict) -> dict:
    prepared_knights = KnightPrepare.knight_prepare(knights)
    result = Battle.battle(
        "Lancelot", "Mordred", "Arthur", "Red Knight", prepared_knights
    )
    return result
