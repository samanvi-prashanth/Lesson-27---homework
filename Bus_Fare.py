class vehicle :
    def __init__(self,capacity) :
        self.seating = capacity
    def fare(self) :
        self.total_fare = self.seating*100
class Bus(vehicle) :
    def __init__(self, capacity):
        vehicle.__init__(self,capacity)
    def fare(self) :
        super().fare()
        self.total_fare = self.total_fare + ((10/100)*self.total_fare)
        return self.total_fare
person = Bus(3)
print('The total fare is',person.fare())