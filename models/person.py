#Parent Class
class Person:
    def __init__(self, person_id, name, email):
        self._person_id = person_id
        self.name = name
        self.email = email

    @property
    def person_id(self):
        return self._person_id

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self, value):
        if not value.strip():
            raise ValueError("Name cannot be empty.")
        self._name = value.strip()

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, value):
        if "@" not in value:
            raise ValueError("Invalid email address.")
        self._email = value.strip()

    def to_dict(self):
        return {"person_id": self._person_id, "name": self._name, "email": self._email}