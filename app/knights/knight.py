class Knight:
    def __init__(
        self,
        specifications: dict
    ) -> None:
        copy_specs = specifications.copy()
        copy_specs["protection"] = 0

        for armor in copy_specs["armour"]:
            copy_specs["protection"] += armor["protection"]

        copy_specs["power"] += copy_specs["weapon"]["power"]

        if copy_specs["potion"] is not None:
            if "power" in copy_specs["potion"]["effect"]:
                point_power = copy_specs["potion"]["effect"]["power"]
                copy_specs["power"] += point_power

            if "protection" in copy_specs["potion"]["effect"]:
                point_prot = copy_specs["potion"]["effect"]["protection"]
                copy_specs["protection"] += point_prot

            if "hp" in copy_specs["potion"]["effect"]:
                point_hp = copy_specs["potion"]["effect"]["hp"]
                copy_specs["hp"] += point_hp

        self.name = copy_specs["name"]
        self.hp = copy_specs["hp"]
        self.power = copy_specs["power"]
        self.protection = copy_specs["protection"]
