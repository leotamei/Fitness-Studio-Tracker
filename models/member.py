# Child class (Many-to-Many with FitnessClass)
from models.person import Person


class Member(Person):
    def __init__(self, person_id, name, email, tier="Standard", booked_class_ids=None):
        super().__init__(person_id, name, email)
        self.tier = tier
        self._booked_class_ids = booked_class_ids or []

    @property
    def tier(self):
        return self._tier

    @tier.setter
    def tier(self, value):
        if value not in ("Standard", "VIP"):
            raise ValueError("Tier must be 'Standard' or 'VIP'.")
        self._tier = value

    @property
    def booked_class_ids(self):
        return self._booked_class_ids

    def to_dict(self):
        data = super().to_dict()
        data["tier"] = self._tier
        data["booked_class_ids"] = self._booked_class_ids
        return data

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["person_id"],
            data["name"],
            data["email"],
            data.get("tier", "Standard"),
            data.get("booked_class_ids", []),
        )