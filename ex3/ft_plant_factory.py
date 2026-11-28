class Plant:
    def __init__(self, name: str, age: int, height: float) -> None:
        self.name: str = name
        self.age: int = age
        self.height: float = height

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 3)}cm, {self.age} days old")


def ft_plant_factory() -> None:
    plants = [
        Plant("Rose", 30, 25),
        Plant("Oak", 365, 200),
        Plant("Cactus", 90, 5),
        Plant("Sunflower", 45, 80),
        Plant("Fern", 120, 15)
    ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()


def main() -> None:
    ft_plant_factory()


if __name__ == "__main__":
    main()
