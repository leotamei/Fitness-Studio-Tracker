# Menus, input validation, error handling
class CLIHandler:
    def __init__(self, studio, storage):
        self.studio = studio
        self.storage = storage

    def run(self):
        while True:
            print("\n=== FITNESS STUDIO TRACKER ===")
            print("1. Add Trainer")
            print("2. Register Member")
            print("3. Create Fitness Class")
            print("4. Book Member into Class")
            print("5. View Trainers & Their Classes (1-to-Many)")
            print("6. View Members & Their Bookings (Many-to-Many)")
            print("7. Update Member Tier")
            print("8. Delete Member")
            print("9. Save & Exit")

            