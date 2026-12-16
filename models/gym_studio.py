# Business logic & relationship coordinator
from models.trainer import Trainer
from models.member import Member
from models.fitness_class import FitnessClass

class GymStudio:
    def __init__(self):
        self.trainers = {}
        self.members = {}
        self.classes = {}

        # --- Create ---
    def add_trainer(self, name, email, specialty):
        t_id = f"T{len(self.trainers) + 1}"
        trainer = Trainer(t_id, name, email, specialty)
        self.trainers[t_id] = trainer
        return trainer

    def add_member(self, name, email, tier="Standard"):
        m_id = f"M{len(self.members) + 1}"
        member = Member(m_id, name, email, tier)
        self.members[m_id] = member
        return member

    def create_class(self, title, schedule, capacity, trainer_id):
        if trainer_id not in self.trainers:
            raise ValueError("Trainer ID does not exist.")
        c_id = f"C{len(self.classes) + 1}"
        fc = FitnessClass(c_id, title, schedule, capacity, trainer_id)
        self.classes[c_id] = fc
        return fc

    # --- Update & Delete ---
    def update_member_tier(self, member_id, new_tier):
        if member_id not in self.members:
            raise ValueError("Member not found.")
        self.members[member_id].tier = new_tier

    def delete_member(self, member_id):
        if member_id not in self.members:
            raise ValueError("Member not found.")
        for fc in self.classes.values():
            if member_id in fc.enrolled_member_ids:
                fc.enrolled_member_ids.remove(member_id)
        del self.members[member_id]

        # --- Many-to-Many Booking ---
    def book_class(self, member_id, class_id):
        if member_id not in self.members or class_id not in self.classes:
            raise ValueError("Invalid Member ID or Class ID.")
        member = self.members[member_id]
        fc = self.classes[class_id]

        if member_id in fc.enrolled_member_ids:
            raise ValueError("Member is already booked in this class.")
        if len(fc.enrolled_member_ids) >= fc.capacity:
            raise ValueError("Class is full.")

        fc.enrolled_member_ids.append(member_id)
        member.booked_class_ids.append(class_id)

        # --- Serialization ---
    def to_dict(self):
        return {
            "trainers": [t.to_dict() for t in self.trainers.values()],
            "members": [m.to_dict() for m in self.members.values()],
            "classes": [c.to_dict() for c in self.classes.values()],
        }

    @classmethod
    def from_dict(cls, data):
        studio = cls()
        for t in data.get("trainers", []):
            obj = Trainer.from_dict(t)
            studio.trainers[obj.person_id] = obj
        for m in data.get("members", []):
            obj = Member.from_dict(m)
            studio.members[obj.person_id] = obj
        for c in data.get("classes", []):
            obj = FitnessClass.from_dict(c)
            studio.classes[obj.class_id] = obj
        return studio
    