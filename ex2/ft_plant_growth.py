
class Plant:
    def __init__(self, name: str, age: int,
                 height: float, growth: float) -> None:
        self.name: str = name
        self.height: float = height
        self.age: int = age
        self.growth: float = growth
        return

    def grow(self) -> None:
        self.height += self.growth
        return

    def grow_older(self) -> None:
        self.age += 1
        return

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 3)}cm, {self.age} days old")
        return


def ft_plant_growth() -> None:
    plants = [
        Plant("Rose", 30, 25, 0.15),
        Plant("Bamboo", 10, 5, 3)
    ]
    initial = {plant.name: plant.height for plant in plants}
    print("=== Garden Plant Growth ===")
    for plant in plants:
        plant.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        for plant in plants:
            plant.grow()
            plant.grow_older()
            plant.show()
    print("")
    for plant in plants:
        print(f"=== Growth this week for {plant.name}: "
              f"{round(plant.height - initial[plant.name], 1)}cm ===")
    return


def main() -> None:
    ft_plant_growth()
    return


if __name__ == "__main__":
    main()
