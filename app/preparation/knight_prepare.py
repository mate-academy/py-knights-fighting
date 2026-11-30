from app.person.knight import Knight


class KnightPrepare:
    @staticmethod
    def knight_prepare(knights: dict) -> list[Knight]:
        knights_list = []
        for value in knights.values():
            knight_name = value["name"]
            knight_protection = 0
            for armor in value["armour"]:
                knight_protection += armor["protection"]
            knight_power = value["power"] + value["weapon"]["power"]
            knight_hp = value["hp"]
            if value["potion"] is not None:
                if "power" in value["potion"]["effect"]:
                    knight_power += value["potion"]["effect"]["power"]
                if "hp" in value["potion"]["effect"]:
                    knight_hp += value["potion"]["effect"]["hp"]
                if "protection" in value["potion"]["effect"]:
                    knight_protection \
                        += value["potion"]["effect"]["protection"]
            knights_list.append(
                Knight(knight_name, knight_protection, knight_power, knight_hp)
            )
        return knights_list
