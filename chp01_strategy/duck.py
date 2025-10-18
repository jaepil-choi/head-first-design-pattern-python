class Duck:
    def quack(self):
        print("Quack")
    
    def swim(self):
        print("Swim")
    
    def display(self):
        pass

class MallardDuck(Duck):
    def display(self):
        print("Mallard Duck")

class RedheadDuck(Duck):
    def display(self):
        print("Redhead Duck")