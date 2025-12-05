class Vehicle:
    def __init__(self,name,mileage,capacity):
        self.name=name
        self.mileage=mileage
        self.capacity=capacity

    def fare(self):
        return self.capacity*100
    
class bus(Vehicle):
    def fare(self):
        amount=super().fare()
        amount+=amount*10/100
        return amount
    
schoolbus = bus("Volvo",12,50)
print("Total bus fare is: ",schoolbus.fare())