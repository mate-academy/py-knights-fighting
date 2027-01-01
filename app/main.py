from app.knights.knight import Knight
from app.knights.knights_deserializer import KnightsDeserializer


def get_ready(knight: Knight) -> Knight:

    # apply armour
    knight.apply_armour()

    # apply weapon
    knight.apply_weapon()

    # apply potion if exist
    knight.apply_potion()

    return knight


def fight(knight1: Knight, knight2: Knight) -> None:
    knight1.hp -= knight2.power - knight1.protection
    knight2.hp -= knight1.power - knight2.protection

    # check if someone fell in battle
    if knight1.hp <= 0:
        knight1.hp = 0

    if knight2.hp <= 0:
        knight2.hp = 0


def battle(knights: dict) -> dict:

    knights = KnightsDeserializer.deserialize(knights)

    # BATTLE PREPARATIONS:
    # lancelot
    lancelot = get_ready(knights["lancelot"])

    # arthur
    arthur = get_ready(knights["arthur"])

    # mordred
    mordred = get_ready(knights["mordred"])

    # red_knight
    red_knight = get_ready(knights["red_knight"])

    # -------------------------------------------------------------------------------
    # BATTLE:

    # 1 Lancelot vs Mordred:
    fight(lancelot, mordred)

    # 2 Arthur vs Red Knight:
    fight(arthur, red_knight)

    # Return battle results:
    return {
        lancelot.name: lancelot.hp,
        arthur.name: arthur.hp,
        mordred.name: mordred.hp,
        red_knight.name: red_knight.hp,
    }
