class Plant:
    def __init__(self, name: str):
        if name is not None:
            self.name = name
        return None

    def set_age(self, age: int):
        if age > 0:
            self._age = age
            print(f"Age is set to {self._age} days old")
            return True
        else:
            print("ERROR! Age can not be below 0 >:(")

    def set_height(self, height: int):
        if height > 0:
            self._height = height
            print(f"Height is set to {self._height}cm tall")

def ft_garden_security() -> None:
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
    ft_garden_security()


if __name__ == "__main__":
    main()
