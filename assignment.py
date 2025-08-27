# ---------------------------
# Assignment 1: Smartphone Class
# ---------------------------

# Base class
class Device:
    def __init__(self, brand):
        self.brand = brand
    
    def info(self):
        return f"This is a device by {self.brand}."


# Child class (Smartphone inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage):
        super().__init__(brand)  # call parent constructor
        self.model = model
        self.__storage = storage  # encapsulated (private)

    # Method to describe the phone
    def specs(self):
        return f"{self.brand} {self.model} with {self.__storage}GB storage."

    # Encapsulation: Getter
    def get_storage(self):
        return self.__storage

    # Encapsulation: Setter
    def upgrade_storage(self, new_storage):
        if new_storage > self.__storage:
            self.__storage = new_storage
            print(f"Storage upgraded to {new_storage}GB ✅")
        else:
            print("New storage must be larger than current storage ❌")


# Example usage
phone1 = Smartphone("Apple", "iPhone 15", 128)
print(phone1.info())         # From parent class
print(phone1.specs())        # From child class

phone1.upgrade_storage(256)  # Encapsulation in action
print(phone1.specs())


# ---------------------------
# Activity 2: Polymorphism Challenge
# ---------------------------

class Vehicle:
    def move(self):
        pass  # placeholder, to be overridden by subclasses


class Car(Vehicle):
    def move(self):
        print("Driving 🚗")


class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")


class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")


# Using polymorphism
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    v.move()
    