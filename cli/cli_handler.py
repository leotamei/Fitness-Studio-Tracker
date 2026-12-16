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

            choice = input("Choose an option (1-9): ").strip()
            try:
                if choice == "1":
                    t = self.studio.add_trainer(
                        input("Name: "), input("Email: "), input("Specialty: ")
                    )
                    print(f"Added Trainer {t.person_id}: {t.name}")

                elif choice == "2":
                    m = self.studio.add_member(
                        input("Name: "),
                        input("Email: "),
                        input("Tier (Standard/VIP): ").strip() or "Standard",
                    )
                    print(f"Registered Member {m.person_id}: {m.name}")

                elif choice == "3":
                    fc = self.studio.create_class(
                        input("Class Title: "),
                        input("Schedule (e.g. Mon 9AM): "),
                        int(input("Capacity: ")),
                        input("Trainer ID (e.g. T1): ").strip().upper(),
                    )
                    print(f"Created Class {fc.class_id}: {fc.title}")

                elif choice == "4":
                    m_id = input("Member ID (e.g. M1): ").strip().upper()
                    c_id = input("Class ID (e.g. C1): ").strip().upper()
                    self.studio.book_class(m_id, c_id)
                    print("Booking confirmed!")

                elif choice == "5":
                    for t in self.studio.trainers.values():
                        led = [
                            c.title
                            for c in self.studio.classes.values()
                            if c.trainer_id == t.person_id
                        ]
                        print(f"[{t.person_id}] {t.name} ({t.specialty}) -> Classes: {led}")

                elif choice == "6":
                    for m in self.studio.members.values():
                        booked = [
                            self.studio.classes[cid].title
                            for cid in m.booked_class_ids
                            if cid in self.studio.classes
                        ]
                        print(f"[{m.person_id}] {m.name} ({m.tier}) -> Booked: {booked}")

                elif choice == "7":
                    m_id = input("Member ID: ").strip().upper()
                    tier = input("New Tier (Standard/VIP): ").strip()
                    self.studio.update_member_tier(m_id, tier)
                    print("Tier updated.")

                elif choice == "8":
                    m_id = input("Member ID to delete: ").strip().upper()
                    self.studio.delete_member(m_id)
                    print("Member deleted.")

                elif choice == "9":
                    self.storage.save(self.studio)
                    print("Saved to JSON. Goodbye!")
                    break
                else:
                    print("Invalid option. Enter 1-9.")

            except ValueError as e:
                print(f"Error: {e}")