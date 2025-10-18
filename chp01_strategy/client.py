from duck import MallardDuck, RedheadDuck, RubberDuck
from behavior import FlyRocketPowered

if __name__ == "__main__":
    # 청둥오리 생성
    mallard = MallardDuck()
    mallard.display()
    mallard.performFly()
    
    # 고무오리 생성
    rubber = RubberDuck()
    rubber.display()
    rubber.performFly() # 처음엔 날지 못함.
    
    rubber.setFlyBehavior(FlyRocketPowered()) # 로켓 추진 기능 set
    rubber.performFly()