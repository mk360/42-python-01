class Plant:
    # everything measured in millimeters
    def __init__(self, name: str, height: int,
                 age: int, growth_speed: int):
        self.name = name
        self.height = height
        self.plant_age = age
        self.growth_speed = growth_speed

    def show(self) -> None:
        capitalized = self.name.capitalize()
        print(f"{capitalized}: {self.height / 10}cm, {self.age} days old")

    def age(self, days: int) -> None:
        self.plant_age += days

    def grow(self):
        i: int = 1
        starting_height: int = self.height
        while i < 8:
            print(f"=== Day {i} ===")
            self.plant_age += 1
            daycount: str = f"{self.age} days old"
            self.height += self.growth_speed
            cur_height: float = self.height / 10
            template = f"{self.name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self.height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")


if __name__ == "__main__":
    rose = Plant("rose", 120, 24, 2)
    print("=== Garden Plant Growth ===")
    rose.show()
    print("")
    formatted: str = rose.name.capitalize()
    print(f"{formatted}: {rose.height / 10}cm, {rose.age} days old")
    rose.grow()
