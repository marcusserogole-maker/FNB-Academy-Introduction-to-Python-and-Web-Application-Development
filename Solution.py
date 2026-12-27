class Animal:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def makeSound(self):
        print(f"My name is {self.name} and I am {self.age} years old")


class Snake(Animal):

    def __init__(self, name, age, length):
        super().__init__(name, age)
        self.length = length

    def makeSound(self):
        print(f"I am a snake and i go SSSSSSS ")


class Lion(Animal):

    def __init__(self, name, age, fColor):
        super().__init__(name, age)
        self.furrcolor = fColor

    def makeSound(self):
        print("I am a lion and i go ROAR")

    def run(self, runSpeed):
        print(f"I am {self.name} and i am running at a speed of {runSpeed} km/h")


class Elephant(Animal):

    def __init__(self, name, age, trunkLength):
        super().__init__(name, age)
        self.trunkLength = trunkLength

    def makeSound(self):
        super().makeSound()
        print("GORRRRRRR")


class ZOO:

    def __init__(self, name, animals):
        self.name = name
        self.animals = animals

    def addAnimal(self, addAnimal):
        self.animals.append(addAnimal)

    def removeAnimal(self, removeAnimal):
        self.animals.remove(removeAnimal)


def demo():
    L1 = Lion("Bob", 20, "yellow")
    S1 = Snake("Steve", 15, 900)

    listAnimal = [L1, S1]

    Z1 = ZOO("Johannesburg Zoo", listAnimal)

    for A in Z1.animals:
        A.makeSound()

    print("--------END OF TEST 1--------")

    E1 = Elephant("Ellie", 30, 150)
    Z1.addAnimal(E1)

    for A in Z1.animals:
        A.makeSound()



    print("--------END OF TEST 2--------")

    # If removeAnimal is correctly defined, this should print for
    # all animals except the lion (Bob)
    Z1.removeAnimal(L1)

    for A in Z1.animals:
        A.makeSound()


    print("--------END OF TEST 3--------")

demo()