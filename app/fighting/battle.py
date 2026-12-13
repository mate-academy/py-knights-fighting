from app.fighting.knights import Knight


def fight(knight1: Knight, knight2: Knight) -> dict:
    knight1.hp -= knight2.power - knight1.protection
    knight2.hp -= knight1.power - knight2.protection
    if knight1.hp <= 0:
        knight1.hp = 0
    if knight2.hp <= 0:
        knight2.hp = 0
    if knight1.hp < knight2.hp:
        print(f"{knight2.name} win!")
    elif knight1.hp > knight2.hp:
        print(f"{knight1.name} win!")
    else:
        print("It's a tie!")
    return {knight1.name: knight1.hp, knight2.name: knight2.hp}
