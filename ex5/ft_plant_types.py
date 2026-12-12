class Plant:
    def __init__(self, name: str, height: float, age: int,
                 growth_rate: float = 0.6) -> None:
        self._name = name
        self._height = height
        self._age = age
        self._growth_rate = growth_rate

    def grow(self) -> None:
        self._height += self._growth_rate

    def age(self, days: int = 1) -> None:
        self._age += days

    def show(self) -> None:
        print(f"{self._name}: {self._height}cm, {self._age} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int,
                 colour: str) -> None:
        super().__init__(name, height, age, 0.4)
        self.colour = colour
        self._bloom = False

    def bloom(self) -> None:
        self._bloom = True

    def show(self) -> None:
        super().show()
        print(f"Colour: {self.colour}")
        if self._bloom:
            print(f"{self._name} is blooming")
        else:
            print(f"{self._name} has yet to bloom")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age, 0.1)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(f"Tree {self._name} produces shade that is "
              f"{self._height:.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide")

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str) -> None:
        super().__init__(name, height, age, 2)
        self.harvest_season = harvest_season
        self.nutritional_value = 0

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def age(self, days: int = 1) -> None:
        super().age(days)
        self._height += float(days) * 2
        self.nutritional_value += days

    def show(self) -> None:
        super().show()
        print(f"Harvest season is {self.harvest_season}")
        print(f"Nutritional value is {self.nutritional_value}")


def main() -> None:
    flower = Flower("Rose", 15.0, 10, "red")
    tree = Tree("Oak", 200.0, 365, 5.0)
    vegetable = Vegetable("Tomato", 5.0, 10, "April")

    print("=== Garden Plant Types ===")
    print("=== Flower")
    flower.show()
    print("The flower will now bloom")
    flower.bloom()
    flower.show()
    print()

    print("=== Tree")
    tree.show()
    print("How much shade does it produce?")
    tree.produce_shade()
    print()

    print("===Vegetable")
    vegetable.show()
    print("The Tomato will age 10 days")
    vegetable.grow()
    vegetable.age(10)
    vegetable.show()


if __name__ == "__main__":
    main()
