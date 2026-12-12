class Plant:
    def __init__(self, name: str):
        if name is not None:
            self.name = name
        return None

    def set_age(self, age: int):
        if age > 0:
            self._age = age
            print(f"Age updated: {self._age} days")
            return True
        else:
            print("Error, age can't be negative")
            print("Age update rejected")
            return False

    def set_height(self, height: float):
        if height > 0:
            self._height = height
            print(f"Height updated: {self._height}cm")
            return True
        else:
            print("Error, height can't be negative")
            print("Height update rejected")
            return False

    def get_age(self):
        if (self._age > 0):
            return (self._age)
        else:
            return None

    def get_height(self):
        if (self._height) > 0:
            return (self._height)
        else:
            return None

    def get_info(self):
        print(f"{self.name}: ", end="")
        try:
            print(f"{self._height}cm, ", end="")
        except Exception:
            pass
        try:
            print(f"{self._age} days old")
        except Exception:
            pass
        return None


def main():
    print("=== Garden Security System ===")
    plant = Plant("Rose")
    plant.set_height(15.0)
    plant.set_age(10)
    print("Current state: ", end="")
    plant.get_info()
    print()
    plant.set_height(25.0)
    plant.set_age(30)
    print()
    plant.set_height(-5.0)
    plant.set_age(-5)
    print()
    print("Current state: ", end="")
    plant.get_info()


if __name__ == "__main__":
    main()
