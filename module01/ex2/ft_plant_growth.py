class Plant:
    name_atr: str
    height_atr: float
    age_atr: int
    rate_atr: float

    def info(self, n: str, h: float, a: int, r: float = 0.8) -> None:
        self.name_atr = n
        self.height_atr = h
        self.age_atr = a
        self.rate_atr = r

    def show(self) -> None:
        print(f"{self.name_atr}: {self.height_atr}cm, {self.age_atr} days old")

    def grow(self) -> None:
        self.height_atr += self.rate_atr
        self.height_atr = round(self.height_atr, 1)

    def age(self, day: int = 1) -> None:
        self.age_atr += day


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    flo = Plant()
    flo.info("Rose", 25.0, 30, 0.8)
    flo.show()
    start = flo.height_atr

    for i in range(1, 8):
        print(f"=== Day {i} ===")
        flo.grow()
        flo.age()
        flo.show()
    print(f"Growth this week: {round(flo.height_atr - start, 1)}cm")
