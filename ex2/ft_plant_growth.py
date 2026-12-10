class Plant:
    # everything measured in millimeters
    def __init__(self, name: str, height: int,
                 age: int, growth_speed: int):
        self.name = name
        self.height = height
        self.p_age = age
        self.growth_speed = growth_speed

    def show(self) -> None:
        capitalized = self.name.capitalize()
        print(f"{capitalized}: {self.height / 10}cm, {self.p_age} days old")

    def age(self, days: int) -> None:
        self.p_age += days

    def grow(self) -> None:
        i: int = 1
        starting_height: int = self.height
        while i < 8:
            print(f"=== Day {i} ===")
            self.p_age += 1
            daycount: str = f"{self.p_age} days old"
            self.height += self.growth_speed
            cur_height: float = self.height / 10
            template = f"{self.name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self.height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")


if __name__ == "__main__":
    rose = Plant("rose", 250, 30, 8)
    print("=== Garden Plant Growth ===")
    rose.show()
    rose.grow()
