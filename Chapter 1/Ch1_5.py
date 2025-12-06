class ParkingLot:
    def __init__(self, capacity, initial_cars):
        self.capacity = capacity
        if initial_cars == []:
            self.cars = [0]
        else:
            self.cars = initial_cars

    def arrive(self, car):
        if car in self.cars:
            print(f"car {car} already in soi")
        elif len(self.cars) - (1 if 0 in self.cars else 0) >= self.capacity:
            print(f"car {car} cannot arrive : Soi Full")
        else:
            if 0 in self.cars:
                self.cars.append(car)
            else:
                self.cars.append(car)
            print(f"car {car} arrive! : Add Car {car}")

    def depart(self, car):
        if car not in self.cars:
            print(f"car {car} cannot depart : Dont Have Car {car}")
        else:
            temp = []
            while self.cars and self.cars[-1] != car:
                temp.append(self.cars.pop())
            self.cars.pop()
            print(f"car {car} depart ! : Car {car} was remove")
            while temp:
                self.cars.append(temp.pop())
            if len(self.cars) == 0:
                self.cars = [0]

    def show(self):
        print(self.cars)

print("******** Parking Lot ********")
inp = input("Enter max of car / car in soi / operation : ")

parts = inp.split(' / ')
max_car = int(parts[0])
cars_str = parts[1].strip()
action_part = parts[2]

action, car = action_part.split()
car = int(car)

if cars_str == "0":
    current_cars = []
else:
    current_cars = []
    for item in cars_str.split(','):
        current_cars.append(int(item))

lot = ParkingLot(max_car, current_cars)

if action == "arrive":
    lot.arrive(car)
elif action == "depart":
    lot.depart(car)

lot.show()
