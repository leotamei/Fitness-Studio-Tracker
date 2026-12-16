# Child class (1-to-Many with FitnessClass)
from models.person import Person

class Trainer(Person):
    def __init__(self, person_id, name, email, speciality):
        super().__init__(person_id, name, email)
        self.speciality = speciality

    @property
    def speciality (self):
        return self._speciality

    @speciality.setter
    def speciality(self, value):
        if not value.strip():
            raise ValueError("Speciality cannot be empty.")
        self._speciality = value.strip()

    def to_dict(self):
        data = super().to_dict()
        data ["specialty"] = self._speciality
        return data

    @classmethod
    def from_dict (cls, data):
        return cls(data["person_id"], data["name"], data["email"], data["specialty"])
    