#Parent Class
class Person:
    """Base class representing a person in the gym studio."""

    def __init__(self, person_id: str, name: str, email: str):
        if not person_id or not person_id.strip():
            raise ValueError("Person ID cannot be empty.")
        self._person_id = person_id.strip()
        self.name = name
        self.email = email

    @property
    def person_id(self) -> str:
        return self._person_id

    @property
    def name(self) -> str:
        return self._name

    @name.setter
    def name(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if not value or "@" not in value or "." not in value.split("@")[-1]:
            raise ValueError("Please provide a valid email address.")
        self._email = value.strip().lower()

    def to_dict(self) -> dict:
        return {
            "person_id": self._person_id,
            "name": self._name,
            "email": self._email,
        }

    def __str__(self) -> str:
        return f"[{self._person_id}] {self._name} ({self._email})"