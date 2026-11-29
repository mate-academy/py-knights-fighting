import app.preparation.fighter as fighter


def apply_armour(knight: fighter.Knight) -> None:
    protection = 0
    if type(knight.armour) is list:
        for armour in knight.armour:
            protection += armour["protection"]
        knight.protection = protection
    # print(knight.protection)


def apply_weapon(knight: fighter.Knight) -> None:
    if knight.weapon is not None:
        knight.power = knight.power + knight.weapon["power"]


def apply_potion(knight: fighter.Knight) -> None:
    if knight.potion is not None:
        if "hp" in knight.potion["effect"]:
            knight.hp = knight.hp + knight.potion["effect"]["hp"]
        if "power" in knight.potion["effect"]:
            knight.power = knight.power + knight.potion["effect"]["power"]
        if "protection" in knight.potion["effect"]:
            knight.protection = (knight.protection
                                 + knight.potion["effect"]["protection"])
        else :
            knight.protection = knight.protection
