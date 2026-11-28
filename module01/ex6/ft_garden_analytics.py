class Plant:

    def __init__(self, n: str = "name",
                 h: float = 5.0,
                 a: int = 1) -> None:
        self._name = n
        self._height = 5.0
        self._age = 1
        self._st = Plant._Stats()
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

    def get_name(self) -> str:
        return self._name

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")
        self._st.add_show()

    def grow(self, extra: float = 0.2) -> None:
        self._height += extra
        self._height = round(self._height, 1)
        self._st.add_grow()

    def age(self, day: int = 1) -> None:
        self._age += day
        self._st.add_age()

    def get_stat(self) -> "Plant._Stats":
        return self._st

    @staticmethod
    def older_year(a: int) -> bool:
        return a > 365

    @classmethod
    def anonym(cls) -> "Plant":
        return cls("Unknown plant", 0.0, 0)

    class _Stats:
        def __init__(self) -> None:
            self._grow = 0
            self._age = 0
            self._show = 0

        def add_grow(self) -> None:
            self._grow += 1

        def add_age(self) -> None:
            self._age += 1

        def add_show(self) -> None:
            self._show += 1

        def display(self) -> None:
            print(f"Stats: {self._grow} grow, "
                  f"{self._age} age, {self._show} show")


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
    class _TreeStats(Plant._Stats):
        def __init__(self) -> None:
            super().__init__()
            self._shade = 0

        def add_shade(self) -> None:
            self._shade += 1

        def display(self) -> None:
            super().display()
            print(f"{self._shade} shade")

    _st: _TreeStats

    def __init__(self, n: str,
                 h: float,
                 a: int, t: float) -> None:
        super().__init__(n, h, a)
        self._st = Tree._TreeStats()
        self._trunk_diameter = t

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diameter}cm")

    def produce_shade(self) -> None:
        self._st.add_shade()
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


class Seed(Flower):
    def __init__(self, n: str,
                 h: float,
                 a: int, c: str) -> None:
        super().__init__(n, h, a, c)
        self._seed = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self._seed}")

    def bloom(self) -> None:
        super().bloom()
        self._seed += 42


def display_stat(plant: Plant) -> None:
    print(f"[statistics for {plant.get_name()}]")
    plant.get_stat().display()


if __name__ == "__main__":
    print("=== Garden statistics ===")

    print()
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.older_year(30)}")
    print(f"Is 400 days more than a year? -> {Plant.older_year(400)}")

    print()
    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    rose.show()
    display_stat(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    display_stat(rose)

    print()
    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    oak.show()
    display_stat(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_stat(oak)

    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow(30.0)
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_stat(sunflower)

    print()
    print("=== Anonymous")
    unknown = Plant.anonym()
    unknown.show()
    display_stat(unknown)
