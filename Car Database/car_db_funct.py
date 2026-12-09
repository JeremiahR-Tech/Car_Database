# Base Functions:
# 1) Input Car Data - Year, Model, Brand, Color, License Plate
# 2) Lookup (search) Car Data
# 3) Change Car Data
# 4) Remove Car Data

"""
Input Car Data
Return (Dict)
Adds car data into dictionary
"""
def input_car_data(car_hashtable):
    # Getting user input for car features

    while(True):
        print("What is the license plate of the car?")
        license_plate = input()
        print("What is the brand of the car?")
        car_brand = input()
        print("What is the model of the car?")
        car_model = input()
        print("What is the color of the car?")
        car_color = input()
        print("What is the year of the car?")
        car_year = input()

        # Adding car data into the hashtable
        car_hashtable[license_plate] = {
            'Model': car_model,
            'Brand': car_brand,
            'Color': car_color,
            'Year': car_year
        }
#        print("[DEBUG] -- Car Details --")
#        print(f"{license_plate} | {car_hashtable[license_plate]}")
#        print(f"[DEBUG-INPUT_CAR_DATA] {car_hashtable}")

        while(True):
            print("Do you have another vehicle you'd like to add?(y/n)")
            choice = input()
#            print(f"{choice}")
            if choice.lower() == ("y"):
                break
            elif choice.lower() == ("n"):
#                print("[DEBUG-INPUT_CAR_DATA] return with Hashtable?")
                return car_hashtable
            else:
                print("Incorrect choice. Please enter either 'y' or 'n'")
                choice = input()

"""
Lookup CAR DATA
Return (None)
Display Car Data & search and can also add if not found
"""
def lookup_car(hashtable, license_plate="TEST"):
    if(license_plate == "TEST"):
        print("What is the license plate of the car?")
        license_plate = input()

    if(isinstance(hashtable,dict)): # For dev mistake of adding a dict
#        print(f"[DEBUG] {license_plate} | {hashtable[license_plate]}")
        try:
            if(license_plate in hashtable): # License plate found
                print("-- Car Details --")
                print(f"{license_plate} | {hashtable[license_plate]}")
            else:
                print("License Plate not found. Would you like to create car information?(y/n)")
                choice = input()
                while (True):
                    if choice.lower() == ('y'):
                        hashtable = input_car_data(hashtable)
                        return
                    elif choice.lower() == ('n'):
                        return
                    else:
                        print("Incorrect choice. Please enter either 'y' or 'n'")
                        choice = input()
        except:
            print("[ERROR] Error exception occured")
            return
    else:
        print("[DEV-ERROR] Please enter a dict in function.")
        return

"""
CHANGE CAR DATA
Return (None)
Change Car Data and can also add if not found
"""
def change_car_data(hashtable, license_plate="TEST"):
    if (license_plate == "TEST"):
        print("What is the license plate of the car?")
        license_plate = input()

    if (isinstance(hashtable, dict)):  # For dev mistake of adding a dict
        #        print(f"[DEBUG] {license_plate} | {hashtable[license_plate]}")
        try:
            while(True):
                if (license_plate in hashtable):  # License plate found
                    print("-- Car Details --")
                    print(f"{license_plate} | {hashtable[license_plate]}")

                    # Change Car Data
                    print("1) Change Model")
                    print("2) Change Brand")
                    print("3) Change Color")
                    print("4) Change Year")
                    print("5) EXIT")
                    menu_choice = int(input())

                    match menu_choice:
                        case 1: # Model
                            print(f"Current Model: {hashtable[license_plate]['Model']}")
                            print("New Model: ", end="")
                            model = input()
                            hashtable[license_plate]['Model'] = model
                        case 2: # Brand
                            print(f"Current Brand: {hashtable[license_plate]['Brand']}")
                            print("New Brand: ", end="")
                            brand = input()
                            hashtable[license_plate]['Brand'] = brand
                        case 3: # Color
                            print(f"Current Color: {hashtable[license_plate]['Color']}")
                            print("New Color: ", end="")
                            color = input()
                            hashtable[license_plate]['Color'] = color
                        case 4: # Year
                            print(f"Current Year: {hashtable[license_plate]['Year']}")
                            print("New Year: ", end="")
                            year = input()
                            hashtable[license_plate]['Year'] = year
                        case 5:
                            return

                else:
                    print("License Plate not found. Would you like to create car information?(y/n)")
                    choice = input()
                    while (True):
                        if choice.lower() == ('y'):
                            hashtable = input_car_data(hashtable)
                            return
                        elif choice.lower() == ('n'):
                            return
                        else:
                            print("Incorrect choice. Please enter either 'y' or 'n'")
                            choice = input()
        except:
            print("[ERROR] Error exception occured")
            return
    else:
        print("[DEV-ERROR] Please enter a dict in function.")
        return

"""
REMOVE CAR DATA
Return (None)
Remove car data and does nothing if not avaliable
"""
def remove_car_data(hashtable, license_plate="TEST"):
    if (license_plate == "TEST"):
        print("What is the license plate of the car?")
        license_plate = input()

    if (isinstance(hashtable, dict)):  # For dev mistake of adding a dict
        #        print(f"[DEBUG] {license_plate} | {hashtable[license_plate]}")
        try:
            while(True):
                if (license_plate in hashtable):  # License plate found
                    print("-- Car Details --")
                    print(f"{license_plate} | {hashtable[license_plate]}")

                    # Remove Car Data
                    while (True):
                        print("Are you sure you want to remove the car data above?(y/n)")
                        choice = input()
                        if choice.lower() == ('y'):
                            hashtable.pop(license_plate, None)
 #                           print(f"[DEBUG-Remove_car_data] {hashtable}")
                            return
                        elif choice.lower() == ('n'):
                            return
                        else:
                            print("Incorrect choice. Please enter either 'y' or 'n'")

                else:
                    print("License Plate not in found.\n")
                    return
        except:
            print("[ERROR] Error exception occured")
            return
    else:
        print("[DEV-ERROR] Please enter a dict in function.")
        return