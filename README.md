# Fitness Studio Tracker

A Python Command-Line Interface (CLI) application built with Object-Oriented Programming (OOP) principles to help small fitness studios manage trainers, members, fitness classes, and class bookings with persistent JSON storage.

---

## Features

- **Trainer Management:** Add trainers with specialties and view all classes assigned to them.
- **Member Management:** Register members (`Standard` or `VIP`), update membership tiers, and delete members.
- **Fitness Class Scheduling:** Create fitness classes linked to specific trainers with maximum capacity limits.
- **Class Bookings:** Book members into classes while preventing duplicate bookings and overbooking.
- **JSON Data Persistence:** Automatically saves and loads all studio records and object relationships using `data/gym_data.json`.

---

## Project Structure

```text
gym_tracker/
├── models/
│   ├── __init__.py
│   ├── person.py          # Parent class (Person)
│   ├── trainer.py         # Child class (Trainer)
│   ├── member.py          # Child class (Member)
│   ├── fitness_class.py   # FitnessClass model
│   └── gym_studio.py      # Central manager coordinating logic and relationships
├── storage/
│   ├── __init__.py
│   └── json_storage.py    # Handles saving/loading data to JSON
├── cli/
│   ├── __init__.py
│   └── cli_handler.py     # Interactive command-line menu and input handling
├── data/
│   └── gym_data.json      # Auto-generated JSON storage file
├── main.py                # Application entry point
├── .gitignore
└── README.md