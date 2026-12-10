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

    def grow(self) -> None:
        i: int = 1
        starting_height: int = self.height
        while i < 8:
            daycount: str = f"{self.p_age} days old"
            print(f"=== Day {i} ===")
            self.p_age += 1
            self.height += self.growth_speed
            cur_height: float = self.height / 10
            template = f"{self.name.capitalize()}: {cur_height}cm, {daycount}"
            print(template)
            i += 1
        total_growth: int = self.height - starting_height
        print(f"Growth this week: {total_growth / 10}cm")


class PlantFactory:
    def __init__(self) -> None:
        pass

    def create_plant(self, name: str, age: int, base_height: int,
                     growth_speed: int) -> Plant:
        return Plant(name, base_height, age, growth_speed)


if __name__ == "__main__":
    rose: Plant = Plant("rose", 250, 30, 4)
    oak: Plant = Plant("oak", 2000, 365, 1)
    cactus: Plant = Plant("cactus", 50, 90, 4)
    sunflower: Plant = Plant("sunflower", 800, 45, 10)
    fern: Plant = Plant("fern", 150, 120, 8)
    print("=== Plant Factory Output ===")
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    oak.show()
    print("Created: ", end="")
    cactus.show()
    print("Created: ", end="")
    sunflower.show()
    print("Created: ", end="")
    fern.show()
