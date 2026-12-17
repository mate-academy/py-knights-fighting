from app.knights import Knight


def battle(knights: dict) -> dict:
    fighters = {}
    result = {}

    for name, data in knights.items():
        knight_obj = Knight(
            data["name"],
            data["power"],
            data["hp"]
        )
        knight_obj.prepare(
            data["weapon"],
            data["armour"],
            data["potion"]
        )

        fighters[name] = knight_obj

    fighters["lancelot"].fight(fighters["mordred"])
    fighters["arthur"].fight(fighters["red_knight"])

    for _, data in fighters.items():
        result[data.name] = data.hp

    return result
