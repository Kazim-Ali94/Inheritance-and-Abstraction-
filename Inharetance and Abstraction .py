from abc import ABC

class animal(ABC):
    def __init__(self,name,habitat):
        self.name=name
        self.habitat=habitat
    def display(self):
        print("name ",self.name,"habitat ",self.habitat)
    def speak(self):
        pass        
class dog(animal):
    def __init__(self, name, habitat , breed):
        super().__init__(name, habitat)
        self.breed=breed
    def speak(self):
        print(self.name,self.breed,"says woof woof")
d=dog("Jacky","home","Pointer")
d.display()
d.speak()
