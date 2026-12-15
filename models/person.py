# Parent class
class Person:
    def __init__(self, person_id: str, name: str, email: str):
        self._person_id = person_id
        self.name = name
        self.email = email  #uses setter for validation

        @property
        def person_id(self) -> str:
            return self._person_id

        @property
        def name(self) -> str:
            return self._name

        @name.setter
        def name(self, value: str):
            if not value or not value.strip():
                raise ValueError("Name cannot be empty.")
            self._name = value.strip()

        @property
        def email(self) -> str:
            return self.email

        @email.setter
        def email(self, value: str):
            if "@" not in value:
                raise ValueError("Invalid email address.")
            self._email = value.strip()
            


