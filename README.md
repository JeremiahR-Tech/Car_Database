
# 🚗 JR's Car Catalogue

A command-line car database management program built with Python. This project uses Python dictionaries to store, search, modify, and remove vehicle information through an interactive menu system.

## 📖 Project Overview

JR's Car Catalogue is a simple database management application designed to organize vehicle information. Users can create and manage vehicle records using their license plate as a unique identifier.

The project focuses on practicing Python fundamentals, including dictionaries, functions, modular programming, loops, conditional statements, and user input.

## ✨ Features

- **Add Vehicles:** Register new vehicles with their license plate, brand, model, color, and year.
- **Search Vehicles:** Look up existing vehicle records using a license plate.
- **Modify Vehicle Information:** Update individual vehicle attributes, including model, brand, color, and year.
- **Remove Vehicles:** Delete vehicle records from the database with a confirmation prompt.
- **Interactive Menu:** Navigate database operations through a command-line interface.
- **User Login:** Enter a username to personalize the catalogue session.

## 🛠️ Technologies & Concepts

| Technology | Purpose |
|---|---|
| Python | Primary programming language |
| Dictionaries | Store and organize vehicle records |
| Functions | Separate database operations into reusable components |
| Match-Case | Handle menu navigation and user selections |
| Loops | Maintain interactive menus and input validation |
| Conditional Statements | Control database operations and user decisions |
| Modules | Separate the main program from its supporting functions |

## 📂 Project Structure

```text
Car-Database/
│
├── 20261204_car-database.py   # Main application and menu system
├── car_db_funct.py            # Database management functions
└── README.md                  # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.10 or newer
- A code editor (Visual Studio Code recommended)

### Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/JeremiahR-Tech/Car-Database.git
   ```

2. Navigate to the project directory:

   ```bash
   cd Car-Database
   ```

3. Run the application:

   ```bash
   python 20261204_car-database.py
   ```

## 💻 How It Works

When the program starts, users are prompted to enter a login name. They are then presented with the main menu:

```text
Welcome to JR's Car Catalogue!
Enter your login name: Jeremiah

Welcome Jeremiah to JR's Car Catalogue!

1) Input Car Data
2) Lookup (search) Car Data
3) Change Car Data
4) Remove Car Data
5) Exit

Enter your choice:
```

### Vehicle Data Structure

Vehicle records are stored in a Python dictionary, using the license plate as the key.

Each vehicle contains four additional attributes:

```python
car_hashtable = {
    "ABC123": {
        "Model": "Mustang",
        "Brand": "Ford",
        "Color": "Red",
        "Year": "2024"
    }
}
```

This structure allows the program to retrieve and modify individual vehicle records using their license plate.

## 📚 Learning Objectives

This project was developed to strengthen my understanding of Python programming and practical data management.

Key learning objectives include:

- Understanding how dictionaries can function as simple database structures.
- Organizing code into reusable functions and separate modules.
- Implementing CRUD operations (Create, Read, Update, Delete).
- Managing user interaction through command-line interfaces.
- Practicing nested dictionaries and accessing stored data.
- Applying conditional logic and loops to manage application workflows.

## 🔮 Future Improvements

Potential improvements and features for future development:

- [ ] Implement persistent data storage using JSON or a database.
- [ ] Add password authentication and user account management.
- [ ] Improve input validation and error handling.
- [ ] Prevent duplicate license plate entries.
- [ ] Add the ability to list all registered vehicles.
- [ ] Implement more advanced vehicle search and filtering options.
- [ ] Develop a graphical user interface (GUI).

## 👨‍💻 Author

**Jeremiah Richard**

- GitHub: [@JeremiahR-Tech](https://github.com/JeremiahR-Tech)

---

*Developed as a Python programming project to explore data structures, modular programming, and database management concepts.*
