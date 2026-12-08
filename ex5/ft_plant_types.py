class Plant:
    # everything measured in millimeters
    def __init__(self, name: str, age: int, height: int) -> None:
        self.name = name
        self._age = age
        self.height = height
        self.growth_speed = 5

    def show(self) -> None:
        capitalized = self.name.capitalize()
        print(f"{capitalized}: {self.height / 10}cm, {self._age} days old")

    def grow(self, days: int) -> None:
        i: int = 1
        starting_height: int = self.height
        while i < days:
            print(f"=== Day {i} ===")
            self._age += 1
            daycount: str = f"{self._age} days old"
            self.height += self.growth_speed
            cur_height: float = self.height / 10
            template = f"{self.name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self.height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")

    def age(self, days: int) -> None:
        self._age += days


class Flower(Plant):
    def __init__(self, name: str, age: int, height: int, color: str) -> None:
        super().__init__(name, age, height)
        self.color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color.capitalize()}")
        if self._bloomed:
            print(f"{self.name} is blooming beautifully!")
        else:
            print(f"{self.name} has not bloomed yet")

    def bloom(self) -> None:
        super().show()
        self._bloomed = True


class Tree(Plant):
    def __init__(self, name: str, age: int, height: int,
                 trunk_diam: int, shade_h: int, shade_w: int):
        super().__init__(name, age, height)
        self.trunk_diam = trunk_diam
        self.shade_h = shade_h
        self.shade_w = shade_w

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diam / 10}cm")

    def produce_shade(self) -> None:
        shade_template = f"{self.shade_h}cm long and {self.shade_w} wide."
        print(f"Tree {self.name} now produces a shade of {shade_template}")


class Vegetable(Plant):
    def __init__(self, name: str, age: int, height: int,
                 harvest_season: str):
        super().__init__(name, age, height)
        self.nutritional_value = 0
        self.harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self.harvest_season.capitalize()}")
        print(f"Nutritional value: {self.nutritional_value}")

    def grow(self, days: int) -> None:
        super().grow(days)
        self.nutritional_value += days


if __name__ == "__main__":
    veg = Vegetable("tomato", 2, 180, "april")
    veg.grow(4)
    veg.show()
    flower = Flower("rose", 1, 120, "red")
    flower.show()
    flower.bloom()
    flower.show()
