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
        else:
            print("BE CAREFUL YOU MISTYPED A CALL TYPE")


class Plant:
    # everything measured in millimeters
    def __init__(self, name="Anonymous Plant", age=1, height=10) -> None:
        self.name = name
        self._age = age
        self.height = height
        self.growth_speed = 5
        self.__call_tracker = CallsTracker()

    def show(self) -> None:
        capitalized = self.name.capitalize()
        print(f"{capitalized}: {self.height / 10}cm, {self.age} days old")
        self.__call_tracker.track("show")

    def display_stats(self) -> None:
        grow_template = f"{self.__call_tracker.grow_calls} grow"
        age_template = f"{self.__call_tracker.age_calls} age"
        show_template = f"{self.__call_tracker.show_calls} show"
        print(f"Stats: {grow_template}, {age_template}, {show_template}")

    def grow(self, days: int) -> None:
        i: int = 1
        self.__call_tracker.track("grow")
        starting_height: int = self.height
        while i < days:
            print(f"=== Day {i} ===")
            self._age += 1
            daycount: str = f"{self.age} days old"
            self.height += self.growth_speed
            cur_height: float = self.height / 10
            template = f"{self.name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self.height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")

    def age(self, days: int) -> None:
        self._age += days

    @staticmethod
    def check_age(age: int) -> None:
        print(f"Is {age} days more than a year? -> {age >= 365}")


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
