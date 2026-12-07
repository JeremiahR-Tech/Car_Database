"""
# Project Name: Car Database
# Project Author: Jeremiah Richard
# Project Start: 12/4/2026
# Last Verified time of work: 12/7/2026
"""

"""
# Project Description:
# Lets make a database to store car information
# The database should collect the following information:
# Model, Make, Color, License Plate
# User should be able to store car above information, change information and remove it
"""

"""
# Lets first start with a login by name then switch for the menu
# **) Sign in
# 1) Input Car Data
# 2) Lookup (search) Car Data
# 3) Change Car Data
# 4) Remove Car Data
# 5) Exit
"""

# Global Constant Variables


print("Welcome to JR's Car Catalogue!")

# USER LOGIN
login = input("Enter your login name: ")
# password = input("Enter your password: ")

# USER MENU
# User an infinite while loop that'll break on exit
while True:
    # Menu
    print("Welcome "+login+" to JR's Car Catalogue!")
    print("1) Input Car Data")
    print("2) Lookup (search) Car Data")
    print("3) Change Car Data")
    print("4) Remove Car Data")
    print("5) Exit")

    # User input for menu
    choice = int(input("Enter your choice: "))
    match choice:
        case 1: # Input Car Data
            print("[DEBUG] I'm in case 1")
        case 2: # Search Car Data
            print("[DEBUG] I'm in case 2")
        case 3: # Change Car Data
            print("[DEBUG] I'm in case 3")
        case 4: # Remove Car Data
            print("[DEBUG] I'm in case 4")
        case 5: # EXIT
            break