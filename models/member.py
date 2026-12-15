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
        
        @property
        def booked_class_ids(self)-> list[str]:
            return list (self._booked_class_ids) #returns a copy to protect internal list

        def add_class_id(self, class_id: str):
            if class_id not in self._booked_class_ids:
                self._booked_class_ids.append(class_id)

        def remove_class_id(self, class_id: str):
            if class_id in self._booked_class_ids:
                self._booked_class_ids.remove(class_id)

        def to_dict(self) -> dict:
            return{
              "person_id": self.person_id,
              "name": self.name,
              "email": self.email,
              "tier":self.tier,
              "booked_class_ids": self._booked_class_ids
            }             

        @classmethod
        def from_dict(cls, data: dict) -> "Member":
            return cls(
                person_id=data["person_id"]
                name=data["name"]
                email=data["email"]
                tier=data["tier"]
                booked_class_ids=data.get("booked_class_ids", [])
            )   
