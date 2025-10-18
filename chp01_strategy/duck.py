class Duck:
    def quack(self): # 오리에 따라 달라짐. 
        print("Quack")
    
    def swim(self): # 오리에 따라 달라지지 않음. (constant)
        print("Swim")
    
    def fly(self): # 오리에 따라 달라짐. 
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