from abc import ABC, abstractmethod
from behavior import (
    FlyBehavior, 
    FlyWithWings,
    FlyNoWay,
    QuackBehavior,
    Quack,
    Squeak,
    MuteQuack,
    )

class Duck(ABC):
    # 생성자를 통한 의존성 주입 (Constructor Injection)
    def __init__(self, quack_behavior: QuackBehavior = None, fly_behavior: FlyBehavior = None):
        self.quack_behavior = quack_behavior
        self.fly_behavior = fly_behavior
    
    def swim(self): # 오리에 따라 달라지지 않음. (constant)
        print("Swim")
    
    def display(self):
        pass

    def performQuack(self):
        # DIP (Dependency Inversion Principle) 행동을 위임. 
        self.quack_behavior.quack()
    
    def performFly(self):
        self.fly_behavior.fly()
    
    def setFlyBehavior(self, fly_behavior: FlyBehavior):
        self.fly_behavior = fly_behavior
    
    def setQuackBehavior(self, quack_behavior: QuackBehavior):
        self.quack_behavior = quack_behavior

class MallardDuck(Duck):
    def __init__(self):
        super().__init__(quack_behavior=Quack(), fly_behavior=FlyWithWings())
    
    def display(self):
        print("Mallard Duck")

class RedheadDuck(Duck):
    def __init__(self):
        super().__init__(quack_behavior=Quack(), fly_behavior=FlyWithWings())
    
    def display(self):
        print("Redhead Duck")

class RubberDuck(Duck):
    def __init__(self):
        super().__init__(quack_behavior=Squeak(), fly_behavior=FlyNoWay())
    
    def display(self):
        print("Rubber Duck")

