class Animal:
    
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def eat(self):
        print("Animal is eating")


class Zebra(Animal): # class Zebra(Animal):
    # Zebra inherits attributes and methods from the Animal parent class.
    
    def __init__(self, name, age, numofHooves):
        super().__init__(name, age)
        self.number_of_Hooves = numofHooves
        # super().__init__() calls the parent constructor
        # to initialise the inherited name and age attributes.
        
    def run(self):
        print('Zebra is running')

zebra1 = Zebra('Benny', 19, 2)
zebra1.eat()
zebra1.run()

