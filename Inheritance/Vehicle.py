class Vehicle:
    def __init__ (self, name, max_speed, mileage):
        self.name = name
        self.max_speed = max_speed
        self.mileage = mileage
    
class Bus(Vehicle):
        pass

School_Bus = Bus("School Volvo","180","12")
print("School Bus Name: ",School_Bus.name,", School Bus Max Speed: ",School_Bus.max_speed," , School Bus Mileage: ",School_Bus.mileage)
