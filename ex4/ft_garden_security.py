class Plant:
    # everything measured in millimeters
    def __init__(self, name: str, height: int,
                 age: int, growth_speed: int):
        self._name = name
        self._height = height
        self._p_age = age
        self._growth_speed = growth_speed

    def set_height(self, height: int) -> None:
        if height < 0:
            print(f"{self._name.capitalize()}: ", end="")
            print("Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height / 10}cm")

    def set_age(self, age: int) -> None:
        if age < 0:
            print(f"{self._name.capitalize()}: ", end="")
            print("Error, age can't be negative")
            print("Age update rejected")
        else:
            self._p_age = age
            print(f"Age updated: {self._p_age} days")

    def show(self) -> None:
        capitalized = self._name.capitalize()
        print(f"{capitalized}: {self._height / 10}cm, {self._p_age} days old")

    def grow(self) -> None:
        i: int = 1
        starting_height: int = self._height
        while i < 8:
            daycount: str = f"{self._p_age} days old"
            print(f"=== Day {i} ===")
            self._p_age += 1
            self._height += self._growth_speed
            cur_height: float = self._height / 10
            template = f"{self._name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self._height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")


if __name__ == "__main__":
    print("== Garden Security System ==")
    rose = Plant("rose", 150, 10, 4)
    print("Plant created: ", end="")
    rose.show()
    print("")
    rose.set_height(250)
    rose.set_age(30)
    print("")
    rose.set_height(-400)
    rose.set_age(-2)
    print("")
    print("Current state: ", end="")
    rose.show()
