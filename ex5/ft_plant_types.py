class Plant:
    # everything measured in millimeters
    def __init__(self, name: str, height: int, age: int) -> None:
        self._name = name
        self._age = age
        self._height = height
        self._growth = 21

    def show(self) -> None:
        capitalized = self._name.capitalize()
        print(f"{capitalized}: {self._height / 10}cm, {self._age} days old")

    def grow(self, days: int) -> None:
        i: int = 1
        starting_height: int = self._height
        while i < days:
            self._height += self._growth
            i += 1
        total_growth: int = self._height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")

    def age(self, days: int) -> None:
        self._age += days


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self._color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self._color}")
        if self._bloomed:
            print(f"{self._name.capitalize()} is blooming beautifully!")
        else:
            print(f"{self._name.capitalize()} has not bloomed yet")

    def bloom(self) -> None:
        self._bloomed = True


class Tree(Plant):
    def __init__(self, name: str, age: int, height: int,
                 trunk_diam: int, shade_h: int, shade_w: int):
        super().__init__(name, age, height)
        self._trunk_diam = trunk_diam
        self._shade_h = shade_h
        self._shade_w = shade_w

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diam / 10}cm")

    def produce_shade(self) -> None:
        shade_h = self._shade_h / 10
        shade_w = self._shade_w / 10
        shade_template = f"{shade_h}cm long and {shade_w}cm wide."
        capitalized = self._name.capitalize()
        print(f"Tree {capitalized} now produces a shade of {shade_template}")


class Vegetable(Plant):
    def __init__(self, name: str, age: int, height: int,
                 harvest_season: str):
        super().__init__(name, age, height)
        self._nutritional_value = 0
        self._harvest_season = harvest_season

    def show(self) -> None:
        super().show()
        print(f"Harvest season: {self._harvest_season.capitalize()}")
        print(f"Nutritional value: {self._nutritional_value}")

    def grow(self, days: int) -> None:
        super().grow(days)
        self._nutritional_value += days


if __name__ == "__main__":
    print("=== Garden Plant Types ===")
    print("=== Flower")
    rose = Flower("rose", 150, 10, "red")
    rose.show()
    rose.bloom()
    rose.show()
    print("")
    print("=== Tree")
    tree = Tree("oak", 2000, 365, 50, 2000, 50)
    tree.show()
    tree.produce_shade()
    print("")
    print("=== Vegetable")
    tomato = Vegetable("tomato", 50, 10, "april")
    tomato.show()
    tomato.grow(20)
    tomato.age(20)
    tomato.show()
