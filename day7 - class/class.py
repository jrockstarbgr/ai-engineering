class Car:
    type_name = "suv"
    fuel_capacity = 45
    engine_type = "petrol"
    color = "red"
    position = 0

    def honk(self):
        print("Tin! Tin!")

    def move_forward(self) :
        self.position += 1

    def brake(self):
        print("brake!")

car_john = Car()
car_emily = Car()
print(car_john.color) # red
print(car_emily.color) # red

car_john. honk()
car_emily. honk()

car_john.move_forward()
print(car_john.position)
print(car_emily.position)
