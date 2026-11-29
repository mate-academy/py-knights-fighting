import app.preparation.fighter as fighter


def transform_data(data: dict) -> list:
    knights_list = []
    for key, value in data.items():
        (knights_list.append
            (
            fighter.Knight
                (
                name=value["name"],
                power=value["power"],
                hp=value["hp"],
                armour=value["armour"],
                weapon=value["weapon"],
                potion=value["potion"]
                )
            )
        )
    return knights_list
