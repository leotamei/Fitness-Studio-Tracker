# Child class (Many-to-Many with FitnessClass)
from models.person import Person

class Member(Person):
    VALID_TIERS = ("Standard", "VIP")

    def __init__(self, person_id: str, name: str, email: str, tier: str = "Standard", booked_class_ids: list[str] | None = None):
        super().__init__(person_id, name, email)
        self.tier = tier
        self.booked_class_ids = booked_class_ids if booked_class_ids is not None else []

        @property
        def tier (self) -> str:
            return self.tier

        @tier.setter
        def tier(self, value: str):
            if value not in self.VALID_TIERS:
                raise ValueError(f"Tier must be one of {self.VALID_TIERS}.")
            self._tier = value
            