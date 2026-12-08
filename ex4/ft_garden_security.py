class Plant:
    # everything measured in millimeters
    def __init__(self, name: str, growth_speed: int):
        self.name = name
        self.growth_speed = growth_speed
        self._age = 0
        self.height = 0

    def set_height(self, height: int):
        if height < 0:
            print(f"{self.name.capitalize()}: ", end="")
            print("Error: height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def set_age(self, age: int):
        if age < 0:
            print(f"{self.name.capitalize()}: ", end="")
            print("Error: age can't be negative")
            print("Age update rejected")
        else:
            self._age = age

    def show(self):
        capitalized = self.name.capitalize()
        print(f"{capitalized}: {self._height / 10}cm, {self._age} days old")

    def grow(self):
        i: int = 1
        starting_height: int = self._height
        while i < 8:
            daycount: str = f"{self._age} days old"
            print(f"=== Day {i} ===")
            self._age += 1
            self._height += self.growth_speed
            cur_height: float = self._height / 10
            template = f"{self.name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self._height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")
