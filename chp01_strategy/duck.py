class Duck:
    def quack(self):
        print("Quack")
    
    def swim(self):
        print("Swim")
    
    def fly(self):
        print("Fly")
    
    def display(self):
        pass

class MallardDuck(Duck):
    def display(self):
        print("Mallard Duck")

class RedheadDuck(Duck):
    def display(self):
        print("Redhead Duck")

class RubberDuck(Duck):
    def quack(self):
        print("Squeak")
    
    def display(self):
        print("Rubber Duck")