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

        
