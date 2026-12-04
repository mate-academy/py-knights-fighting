from app.knights.knight import Knight
from app.fights.history_of_battles import update_history


def fight(
    first_knight: Knight,
    second_knight: Knight
) -> dict:
    first_knight.hp -= second_knight.power - first_knight.protection
    second_knight.hp -= first_knight.power - second_knight.protection

    if first_knight.hp <= 0:
        first_knight.hp = 0

    if second_knight.hp <= 0:
        second_knight.hp = 0

    update_history(knight=first_knight)
    update_history(knight=second_knight)
