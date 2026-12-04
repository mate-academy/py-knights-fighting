from app.knights.knight import Knight


history = {}


def update_history(knight: Knight) -> None:
    history[knight.name] = knight.hp


def check_history() -> dict:
    return history
