class Knight:
    def __init__(
        self,
        specifications: dict
    ) -> None:
        copy_specifications = specifications.copy()
        copy_specifications["protection"] = 0

        for armor in copy_specifications["armour"]:
            copy_specifications["protection"] += armor["protection"]

        copy_specifications["power"] += copy_specifications["weapon"]["power"]

        if copy_specifications["potion"] is not None:
            if "power" in copy_specifications["potion"]["effect"]:
                point_power = copy_specifications["potion"]["effect"]["power"]
                copy_specifications["power"] += point_power

            if "protection" in copy_specifications["potion"]["effect"]:
                point_prot = copy_specifications["potion"]["effect"]["protection"]
                copy_specifications["protection"] += point_prot

            if "hp" in copy_specifications["potion"]["effect"]:
                point_hp = copy_specifications["potion"]["effect"]["hp"]
                copy_specifications["hp"] += point_hp

        self.name = copy_specifications["name"]
        self.hp = copy_specifications["hp"]
        self.power = copy_specifications["power"]
        self.protection = copy_specifications["protection"]
