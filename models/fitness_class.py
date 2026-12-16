# Class entity
class FitnessClass:
    def __init__(self, class_id, title, schedule, capacity, trainer_id, enrolled_member_ids=None):
        self._class_id = class_id
        self.title = title
        self.schedule = schedule
        self.capacity = capacity
        self._trainer_id = trainer_id
        self._enrolled_member_ids = enrolled_member_ids or []

        @property
        def class_id(self):
            return self._class_id

        @property
        def title(self):
            return self.title_id

        @title.setter
        def title(self, value):
         if not value.strip():
            raise ValueError("Title cannot be empty.")
         self._title = value.strip()

         @property
         def schedule(self):
            return self.schedule

         @schedule.setter
         def schedule(self,value):
            self._schedule = value.strip()

        @property
        def capacity (self):
           return self._capacity

        @capacity.setter
        def capacity(self, value):
           if value <= 0:
              raise ValueError("Capacity must be greater than 0")
           self._capacity = value

        @property
        def trainer_id(self):
           return self._trainer_id

        @property
        def enrolled_member_ids(self):
         return self._enrolled_member_ids

        def to_dict(self):
         return {
            "class_id": self._class_id,
            "title": self._title,
            "schedule": self._schedule,
            "capacity": self._capacity,
            "trainer_id": self._trainer_id,
            "enrolled_member_ids": self._enrolled_member_ids,
        }   

        @classmethod
        def from_dicts(cls, data):
           return cls(
              data["class_id"],
              data["title"],
              data["schedule"],
              data["capacity"],
              data["trainer_id"],
              data.get("enrolled_member_ids",[]),
           )
