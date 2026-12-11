class Car:
    def __init__(self, make, model, year, price, used, mileage, doors, available):
        
        self.make = make
        self.model = model
        self.year = year
        self.__price = price
        self.used = used
        self.mileage = mileage
        self.doors = doors
        self.__available = available

    def getAvailable(self):
        return self.__available

    def setAvailable(self, setavailable):
        self.__available = setavailable
        return self.__available
    
    def getPrice(self):
        return self.__price

    def setPrice(self, setprice):
        self.__price = setprice
        return self.__price


    def Stringify(self):
        
        return "Make: " + self.make + "\n" + "Model: " + self.model + "\n" + "Year: " + self.year + "\n" + "Price: " + str(self.__price) + "\n" + "Used: " + self.used + "\n" + "Mileage: " + str(self.mileage) + "\n" + "Doors: " + str(self.doors) + "\n" + "Available: " + self.__available + "\n\n"  
        
    def Mileage(self):
        
        userMileage = int(input("What is the car's updated mileage: "))
        self.mileage = userMileage
    """            
    def Availability(self):
        setavailable = input("What is the availability (True or False): ")
    """   

class Motorcycle(Car):
    def __init__(self, type_, make, model, year, price, used, mileage, doors, available):
        Car.__init__(self, make, model, year, price, used, mileage, doors, available)
        
        self.type_ = type_
        
        self.__price = price
        self.__available = available

    def getAvailable(self):
        return self.__available

    def setAvailable(self, setavailable):
        self.__available = setavailable
        return self.__available

    def Stringify(self):

        return "Make: " + self.make + "\n" + "Model: " + self.model + "\n" +  "Type: " + self.type_ + "\n" + "Year: " + self.year + "\n" + "Price: " + str(self.__price) + "\n" + "Used: " + self.used + "\n" + "Mileage: " + str(self.mileage) + "\n" + "Doors: " + str(self.doors) + "\n" + "Available: " + self.__available + "\n\n"
    

class Truck(Car):
    def __init__(self, type_, bedsize, make, model, year, price, used, mileage, doors, available):
        Car.__init__(self, make, model, year, price, used, mileage, doors, available)
        self.type_ = type_
        self.bedsize = bedsize

        self.__price = price
        self.__available = available

    def getAvailable(self):
        return self.__available

    def setAvailable(self, setavailable):
        self.__available = setavailable
        return self.__available
    
    

    def Stringify(self):

        return "Make: " + self.make + "\n" + "Model: " + self.model + "\n" + "Type: " + self.type_ + "\n" +  "Bedsize: " + self.bedsize + "\n" + "Year: " + self.year + "\n" + "Price: " + str(self.__price) + "\n" + "Used: " + self.used + "\n" + "Mileage: " + str(self.mileage) + "\n" + "Doors: " + str(self.doors) + "\n" + "Available: " + self.__available +  "\n\n"
    
