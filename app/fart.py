import random
import time


class Fortuna:
    @staticmethod
    def fortune1(num: int = 3) -> int:
        res = random.randint(1, num)
        return res

    @staticmethod
    def fortune2(num: int = 3) -> int:
        res = random.randint(1, num)
        return res

    @staticmethod
    def mortal_combat(name: str) -> None:
        print(f"Сражается рыцарь {name}")
        for _ in range(1):
            time.sleep(1)
            print("удар")
            time.sleep(1)
            print("ещё удар")
            time.sleep(1)
        return
