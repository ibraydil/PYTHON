class Plant:

    def __init__(self, n: str = "name",
                 h: float = 5.0,
                 a: int = 1) -> None:
        self._name = n
        self._height = 5.0
        self._age = 1
        if self._check(h, "height"):
            self._height = h
        if self._check(a, "age"):
            self._age = a

    def _check(self, value: float, prop: str) -> bool:
        if value < 0:
            print(f"{self._name}: Error, {prop} can't be negative")
            return False
        return True

    def set_height(self, value: float) -> None:
        if self._check(value, "height"):
            self._height = value
            print(f"Height updated: {self._height}cm")
        else:
            print("Height update rejected")

    def set_age(self, value: int) -> None:
        if self._check(value, "age"):
            self._age = value
            print(f"Age updated: {self._age} days")
        else:
            print("Age update rejected")

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self, extra: float = 0.2) -> None:
        self._height += extra
        self._height = round(self._height, 1)

    def age(self, day: int = 1) -> None:
        self._age += day


class Flower(Plant):
    def __init__(self, n: str,
                 h: float,
                 a: int, c: str) -> None:
        super().__init__(n, h, a)
        self._color = c
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f"Color: {self._color}")
        if not self._bloomed:
            print(f"{self._name} has not bloomed yet")
        else:
            print(f"{self._name} is blooming beautifully!")

    def bloom(self) -> None:
        self._bloomed = True


class Tree(Plant):
    def __init__(self, n: str,
                 h: float,
                 a: int, t: float) -> None:
        super().__init__(n, h, a)
        self._trunk_diameter = t

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self._name} now produces a "
              f"shade of {self._height}cm long and "
              f"{self._trunk_diameter}cm wide.")


class Vegetable(Plant):
    def __init__(self, n: str,
                 h: float,
                 a: int, hs: str) -> None:
        super().__init__(n, h, a)
        self._harvest_season = hs
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self, extra: float = 0.2) -> None:
        super().grow(extra)
        self._nutritional_value += 1

    def age(self, day: int = 1) -> None:
        super().age(day)
        self._nutritional_value += day


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print("\n=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n=== Vegetable")
    tomato = Vegetable("Tomato", 5.0, 10, "April")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    for i in range(20):
        tomato.grow(2.1)
        tomato.age()
    tomato.show()
