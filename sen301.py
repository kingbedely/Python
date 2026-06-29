class Animal:
    def __init__(self, name):
        self.name = name

    def info (self):
        print("Animal name: ", self.name)

class Dog (Animal):
    def __init__(self, name, breed, sound):
        super().__init__(name)
        self.breed = breed
        self.sound = sound

    def details(self):
        print (self.name , " is a ", self.breed)
        print (self.name, self.sound)    

d = Dog ("Buddy" , "Golden Retriever", "barks")
d.info()
d.details()