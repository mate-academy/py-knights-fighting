class Knight:
    def __init__(
        self,
        specifications: dict
    ) -> None:
        specifications["protection"] = 0

        for armor in specifications["armour"]:
            specifications["protection"] += armor["protection"]

        specifications["power"] += specifications["weapon"]["power"]

        if specifications["potion"] is not None:
            if "power" in specifications["potion"]["effect"]:
                point_power = specifications["potion"]["effect"]["power"]
                specifications["power"] += point_power

            if "protection" in specifications["potion"]["effect"]:
                point_prot = specifications["potion"]["effect"]["protection"]
                specifications["protection"] += point_prot

            if "hp" in specifications["potion"]["effect"]:
                point_hp = specifications["potion"]["effect"]["hp"]
                specifications["hp"] += point_hp

        self.name = specifications["name"]
        self.hp = specifications["hp"]
        self.power = specifications["power"]
        self.protection = specifications["protection"]
