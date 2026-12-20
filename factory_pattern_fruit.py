
# Factory Design Pattern Using FruitFactory

class Fruit:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("You selected:", self.name)


class Apple(Fruit):
    def __init__(self):
        super().__init__("Apple")


class Mango(Fruit):
    def __init__(self):
        super().__init__("Mango")


class Banana(Fruit):
    def __init__(self):
        super().__init__("Banana")


# Factory class
class FruitFactory:

    @staticmethod
    def create_fruit(fruit_type):

        if fruit_type.lower() == "apple":
            return Apple()

        elif fruit_type.lower() == "mango":
            return Mango()

        elif fruit_type.lower() == "banana":
            return Banana()

        else:
            return None


# Main program
print("FRUIT FACTORY")

choice = input(
    "Enter fruit name (Apple/Mango/Banana): "
)

fruit = FruitFactory.create_fruit(choice)

if fruit:
    fruit.display()
else:
    print("Invalid fruit selection!")
