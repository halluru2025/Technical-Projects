from Carclass import *
motorcyclelist_ = []
list_ = []
trucklist_ = []


def parseFile():
    
    file = open("Carclass.txt", "r")
    lines = file.readlines()
    mini = []
    list_stripped = []
    for i in lines:
        j = i.rstrip()
        list_stripped.append(j)
    make = ''
    model = ''
    year = ''
    price = ''
    used = ''
    mileage = ''
    doors = ''
    available = ''
    type_ = ''
    bedsize = ''
    for i in list_stripped:
        mini = i.split(': ')
        if mini[0] == "Make":
            make = mini[1]
        elif mini[0] == "Model":
            model = mini[1]
        elif mini[0] == "Year":
            year = mini[1]
        elif mini[0] == "Price":
            price = mini[1]
        elif mini[0] == "Used":
            used = mini[1]
        elif mini[0] == "Mileage":
            mileage = mini[1]
        elif mini[0] == "Doors":
            doors = mini[1]
        elif mini[0] == "Available":
            available = mini[1]
        elif mini[0] == "Type":
            type_ = mini[1]
        elif mini[0] == "Bedsize":
            bedsize = mini[1]
        obj = Car(make, model, year, price, used, mileage, doors, available)
        
        
        if available != '':
            if type_ == "" and bedsize == "":
                obj = Car(make, model, year, price, used, mileage, doors, available)
                list_.append(obj)
                
            elif type_ != "" and bedsize == "":
                obj = Motorcycle(type_, make, model, year, price, used, mileage, doors, available)
                motorcyclelist_.append(obj)
                
            elif type_ != "" and bedsize != "":
                obj = Truck(type_, bedsize, make, model, year, price, used, mileage, doors, available)
                trucklist_.append(obj)

            make = ''
            model = ''
            year = ''
            price = ''
            used = ''
            mileage = ''
            doors = ''
            available = ''
            type_ = ''
            bedsize = ''

        

    for i in list_:
        
        print(i.Stringify())

    for i in motorcyclelist_:

        print(i.Stringify())

    for i in trucklist_:

        print(i.Stringify())
                
                
        
def profFlow():
        
    userInput = ''

    while userInput != 5:
        
        userInput = int(input("\nSelect one of the  options:\n1. Find a Vehicle (using the model)\n2. Add a vehicle \n3. Change a vehicles's availability\n4. Update Mileage\n5. Exit\n\n\tEnter your option here 1-5: "))

        if userInput == 1:
            userFind = input("Write the model of the car here: ")
            for i in list_:
                obj = Car(i.make, i.model, i.year, i.getPrice(), i.used, i.mileage, i.doors, i.getAvailable())
                
                if userFind == i.model:
                    print(obj.Stringify())

            for i in motorcyclelist_:
                obj = Motorcycle(i.type_, i.make, i.model, i.year, i.getPrice(), i.used, i.mileage, i.doors, i.getAvailable())
                
                if userFind == i.model:
                    print(obj.Stringify())

            for i in trucklist_:
                obj = Motorcycle(i.type_, i.make, i.model, i.year, i.getPrice(), i.used, i.mileage, i.doors, i.getAvailable())
                
                if userFind == i.model:
                    print(obj.Stringify())
                    
                    
                   
                    
        elif userInput == 2:
            userVehicleChoice = input("Do you want a Car(C) a Motorcycle(M) or a Truck(T): ")

            if userVehicleChoice == "C":
                
                make = input("Make of the car: ")
                model = input("Model of the car: ")
                year = input("Year of the car: ")
                price = int(input("Price of the car: "))
                used = input("is the car used or not (True or False): ")
                mileage = int(input("Mileage of the car: "))
                doors = int(input("How many doors are on the car: "))
                available = input("Is the car available (True or False): ")

                obj2 = Car(make, model, year, price, used, mileage, doors, available)
                list_.append(obj2)

                print(obj2.Stringify())

            elif userVehicleChoice == "M":

                make = input("Make of the Motorycycle: ")
                model = input("Model of the Motorcycle: ")
                year = input("Year of the Motorcycle: ")
                price = int(input("Price of the Motorcycle: "))
                used = input("is the Motorcycle used or not (True or False): ")
                mileage = int(input("Mileage of the Motorcycle: "))
                doors = 0
                available = input("Is the Motorcycle available (True or False): ")
                type_ = input("Is it a Sport Bike or Standard (Enter either Sport Bike or Standard): ")

                obj3 = Motorcycle(type_, make, model, year, price, used, mileage, doors, available)
                motorcyclelist_.append(obj3)

                print(obj3.Stringify())
                
            elif userVehicleChoice == "T":

                make = input("Make of the Truck: ")
                model = input("Model of the Truck: ")
                year = input("Year of the Truck: ")
                price = int(input("Price of the Truck: "))
                used = input("is the Truck used or not (True or False): ")
                mileage = int(input("Mileage of the Truck: "))
                doors = int(input("How many doors are on the Truck: "))
                available = input("Is the Truck available (True or False): ")
                type_ = input("Is the Truck Full-size or Mid-size (Enter either Full-size or mid-size): ")
                bedsize = input("Is the truck bed long or short (Enter either Long bed or Short bed): ")

                obj4 = Truck(type_, bedsize, make, model, year, price, used, mileage, doors, available)
                trucklist_.append(obj4)

                
                print(obj4.Stringify())
        
        elif userInput == 3:
            userRemove = input("Model of a Vehicle to change availability: ")
            for i in list_:
                if i.model == userRemove:
                    setavailable = input("What is the availability (True or False): ")
                    i.setAvailable(setavailable)
                    print(i.Stringify())
            for i in motorcyclelist_:
                if i.model == userRemove:
                    setavailable = input("What is the availability (True or False): ")
                    i.setAvailable(setavailable)
                    print(i.Stringify())
            for i in trucklist_:
                if i.model == userRemove:
                    setavailable = input("What is the availability (True or False): ")
                    i.setAvailable(setavailable)
                    print(i.Stringify())

        elif userInput == 4:
            userfindMile = input("Write the model of the Vehicle here: ")
            
            for i in list_:
                if i.model == userfindMile:
                    i.Mileage()
                    print(i.Stringify())
            for i in motorcyclelist_:
                if i.model == userfindMile:
                    i.Mileage()
                    print(i.Stringify())
            for i in trucklist_:
                if i.model == userfindMile:
                    i.Mileage()
                    print(i.Stringify())
                    
                            

parseFile()
profFlow()        

print("Program exited\n")

file2 = open("Carclass.txt", "w")

for i in list_:
    string_ = i.Stringify()   
    file2.writelines(string_)

for i in motorcyclelist_:
    string_ = i.Stringify()
    file2.writelines(string_)

for i in trucklist_:
    string_ = i.Stringify()
    file2.writelines(string_)

file2.close()

