# Business logic & relationship coordinator
class FitnessClass:
    def __init__(self, class_id, title, schedule, capacity, trainer_id, enrolled_member_ids=None):
        self._class_id = class_id
        self.title = title
        self.schedule = schedule
        self.capacity = capacity
        self._trainer_id = trainer_id
        self._enrolled_member_ids = enrolled_member_ids or []
        