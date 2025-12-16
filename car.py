car_name = input("enter the car name")
car_module = input("enter the car model")

class car:
    def __init__(self,car,model):
        self.car = car
        self.model = model

class check(car):
    def __init__(self,car,model):
        super().__init__(car,model)

    def buy(self,car,model):
        if self.car == car_name and self.model == car_module:
            return "buy this car"
        else:
            return "dont buy this car"

obj = check('maruti','maruti 800')
print(obj.buy)