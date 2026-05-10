class Food:
    def __init__(self, price, name):
        self.weight=100
        self.price=price
        self.name=name
    def eat(self):
        print("You ate sm")
    def buy(self):
        print("You bought food")
class Fastfood(Food):
    def __init__(self):
        super().__init__(name='Fastfood', price=100)
    def eat(self):
        print("You ate fastfood  -health")

class Salad(Food):
    def __init__(self):
        super().__init__(name='Salad', price=50)
    def eat(self):
        print("You ate salad  +health")
s = Salad()
f = Food(name=Food, price=100)
ff = Fastfood()

f.eat()
f.buy()
ff.eat()
s.eat()

