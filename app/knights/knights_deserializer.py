from app.knights.knight import Knight
from app.knights.weapon import Weapon
from app.knights.potion import Potion, Effect
from app.knights.armour import Armour


class KnightsDeserializer:

    @staticmethod
    def __deserialize_potion(potion: dict) -> Potion:
        effect = None
        if potion["effect"] is not None:
            effect = Effect(
                potion["effect"].get("hp", 0),
                potion["effect"].get("power", 0),
                potion["effect"].get("protection", 0))

        return Potion(
            name=potion["name"],
            effect=effect
        )

    @staticmethod
    def __deserialize_armour(armour_list: dict) -> list[Armour]:
        list_of_armour = []
        for armour_info in armour_list:
            list_of_armour.append(
                Armour(armour_info["part"], armour_info["protection"]))

        return list_of_armour

    @staticmethod
    def __deserialize_weapon(weapon: dict) -> Weapon:
        return Weapon(weapon["name"], weapon["power"])

    @classmethod
    def deserialize(cls, knights_list: dict) -> dict[str, Knight]:
        for key, knight_dict in knights_list.items():
            potion = None
            if knight_dict["potion"]:
                potion = cls.__deserialize_potion(knight_dict["potion"])

            list_of_armour = cls.__deserialize_armour(knight_dict["armour"])
            weapon = cls.__deserialize_weapon(knight_dict["weapon"])

            knights_list[key] = Knight(
                name=knight_dict["name"],
                power=knight_dict["power"],
                hp=knight_dict["hp"],
                armour=list_of_armour,
                weapon=weapon,
                potion=potion)

        return knights_list
