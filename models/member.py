# Child class (Many-to-Many with FitnessClass)
from models.person import Person


class Member(Person):
    """Represents a gym member who can enroll in multiple fitness classes."""

    VALID_TIERS = ("Standard", "VIP")

    def __init__(
        self,
        person_id: str,
        name: str,
        email: str,
        tier: str = "Standard",
        booked_class_ids: list[str] | None = None,
    ):
        super().__init__(person_id, name, email)
        self.tier = tier
        self._booked_class_ids: list[str] = (
            list(booked_class_ids) if booked_class_ids is not None else []
        )

    @property
    def tier(self) -> str:
        return self._tier

    @tier.setter
    def tier(self, value: str) -> None:
        if not value:
            raise ValueError("Membership tier cannot be empty.")
        formatted = value.strip()
        
        # Match case-insensitively against VALID_TIERS
        matched = next(
            (t for t in self.VALID_TIERS if t.lower() == formatted.lower()), None
        )
        if not matched:
            raise ValueError(f"Tier must be one of: {', '.join(self.VALID_TIERS)}.")
        self._tier = matched

    @property
    def booked_class_ids(self) -> list[str]:
        return list(self._booked_class_ids)

    def add_class_id(self, class_id: str) -> None:
        if class_id not in self._booked_class_ids:
            self._booked_class_ids.append(class_id)

    def remove_class_id(self, class_id: str) -> None:
        if class_id in self._booked_class_ids:
            self._booked_class_ids.remove(class_id)

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["tier"] = self._tier
        data["booked_class_ids"] = list(self._booked_class_ids)
        return data

    @classmethod
    def from_dict(cls, data: dict) -> "Member":
        return cls(
            person_id=data["person_id"],
            name=data["name"],
            email=data["email"],
            tier=data.get("tier", "Standard"),
            booked_class_ids=data.get("booked_class_ids", []),
        )

    def __str__(self) -> str:
        return (
            f"{super().__str__()} | Tier: {self._tier} | "
            f"Booked Classes: {len(self._booked_class_ids)}"
        )