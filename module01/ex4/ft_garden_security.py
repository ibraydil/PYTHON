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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    flo = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    flo.show()
    flo.set_height(25.0)
    flo.set_age(30)
    flo.set_height(-5.0)
    flo.set_age(-3)
    print("Current state: ", end="")
    flo.show()
