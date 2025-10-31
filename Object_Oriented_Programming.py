#Name="Oge"
# print(type(Name))
# print(dir(Name))
# dict1={"name":"Moses"}
# print(type(dict1))
# print(dir(dict1))

# a=2
#b=3
# print(type(a and b))
# print(dir(a and b))

class Cars:
    '''for objects cars'''
    def __init__(self,four_wheels,steering,brakes,side_mirrors,dash_boards,wind_screen):
        self.four_wheels=four_wheels
        self.steering=steering
        self.brakes=brakes
        self.side_mirrors=side_mirrors
        self.dash_boards=dash_boards
        self.wind_screen=wind_screen
    def move(self,speed):
        return f"The car is moving at speed {speed}km/hr"
    def carry_load(self):
        return "The car is carrying loads"
    def uses_fuel(self):
        return "The car uses fuel to run"
    def stop(self):
        return "The car stops whenever brake is applied"
# create object/instances of the class
car1=Cars(4,1,2,"black","glass",2)
print(dir(car1))
print(type(car1))
print(car1.four_wheels)  # to call the attributes
print(car1.move(90))  # to call method