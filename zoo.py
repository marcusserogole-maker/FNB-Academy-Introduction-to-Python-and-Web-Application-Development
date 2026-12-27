

class Animal:
    def __init__(self, name, species):
        self.name = name
        self.species = species


A1 = Animal("Leo", "Lion")
A2 = Animal("Mia", "Cat")
A3 = Animal("Max", "Dog")
A4 = Animal("Luna", "Rabbit")

A1.make_sound = "Roar"
A2.make_sound = "Meow"
A3.make_sound = "Woof"
A4.make_sound = "Squeak"

for animal in [A1, A2, A3, A4]:
    print(f"{animal.name} the {animal.species} says {animal.make_sound}")

  