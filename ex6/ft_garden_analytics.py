class CallsTracker:
    def __init__(self) -> None:
        self.grow_calls = 0
        self.age_calls = 0
        self.show_calls = 0

    def track(self, call_type: str) -> None:
        if call_type == "grow":
            self.grow_calls += 1
        elif call_type == "age":
            self.age_calls += 1
        elif call_type == "show":
            self.show_calls += 1


class Plant:
    # everything measured in millimeters
    def __init__(self, name: str = "Unknown Plant",
                 height: int = 0, age: int = 0) -> None:
        self._name = name
        self._age = age
        self._height = height
        self._growth = 5
        self._stats = CallsTracker()

    def display_stats(self) -> None:
        grow_str = f"{self._stats.grow_calls} grow"
        age_str = f"{self._stats.age_calls} age"
        show_str = f"{self._stats.show_calls} show"
        print(f"Stats: {grow_str}, {age_str}, {show_str}")

    def show(self) -> None:
        capitalized = self._name.capitalize()
        print(f"{capitalized}: {self._height / 10}cm, {self._age} days old")
        self._stats.track("show")

    def grow(self, days: int) -> None:
        i: int = 1
        starting_height: int = self._height
        while i < days:
            self._age += 1
            self._height += self._growth
            i += 1
        total_growth: int = self._height - starting_height
        self._stats.track("grow")
        print(f"Growth this week: {total_growth / 10}cm")

    def age(self, days: int) -> None:
        self._age += days
        self._stats.track("age")

    @staticmethod
    def check_age(age: int) -> None:
        print(f"Is {age} days more than a year? -> {age > 365}")


class Flower(Plant):
    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, age, height)
        self.color = color
        self._bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color.capitalize()}")
        capitalized = self._name.capitalize()
        if self._bloomed:
            print(f"{capitalized} is blooming beautifully!")
        else:
            print(f"{capitalized} has not bloomed yet")

    def bloom(self) -> None:
        self._bloomed = True


class TreeCallTracker(CallsTracker):
    def __init__(self) -> None:
        super().__init__()
        self.shade_calls = 0

    def track(self, call_type: str) -> None:
        if call_type == "shade":
            self.shade_calls += 1
        else:
            super().track(call_type)


class Tree(Plant):
    _stats: TreeCallTracker

    def __init__(self, name: str, age: int, height: int,
                 trunk_diam: int, shade_h: int, shade_w: int):
        super().__init__(name, age, height)
        self._trunk_diam = trunk_diam
        self._shade_h = shade_h
        self._shade_w = shade_w
        self._stats = TreeCallTracker()

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self._trunk_diam / 10}cm")

    def display_stats(self) -> None:
        super().display_stats()
        print(f"{self._stats.shade_calls} shade")

    def produce_shade(self) -> None:
        shade_template = f"{self._shade_h}cm long and {self._shade_w}cm wide."
        capitalized = self._name.capitalize()
        self._stats.track("shade")
        print(f"Tree {capitalized} now produces a shade of {shade_template}")


class Seed(Flower):
    def __init__(self, name: str, age: int, height: int, color: str,
                 seeds: int) -> None:
        super().__init__(name, age, height, color)
        self.__max_seeds = seeds
        self.seeds = 0

    def show(self) -> None:
        super().show()
        print(f"Seeds: {self.seeds}")

    def bloom(self) -> None:
        self.seeds = self.__max_seeds
        super().bloom()


def display_plant_stats(plant: Plant) -> None:
    plant.display_stats()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    Plant.check_age(365)
    Plant.check_age(400)
    Plant.check_age(23)
    print("=== Flower")
    rose = Flower("rose", 150, 10, "blue")
    rose.show()
    display_plant_stats(rose)
    rose.grow(24)
    rose.bloom()
    rose.show()
    display_plant_stats(rose)
    print("=== Tree")
    oak = Tree("oak", 1800, 40, 80, 100, 200)
    oak.show()
    display_plant_stats(oak)
    oak.produce_shade()
    anonymous = Plant()
    anonymous.show()
    display_plant_stats(anonymous)
