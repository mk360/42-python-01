class Plant:
    def __init__(self, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self) -> None:
        print(f"{self.name}: {int(self.height / 10)}cm, {self.age} days old")


if __name__ == "__main__":
    plant = Plant("Rose", 250, 30)
    print("=== Garden Plant Registry ===")
    plant.show()
    sunflower = Plant("Sunflower", 800, 45)
    sunflower.show()
    cactus = Plant("Cactus", 150, 120)
    cactus.show()
