# Serialization (to_dict) & Deserialization
import json
import os
from models.gym_studio import GymStudio


class JsonStorage:
    def __init__(self, filepath="data/gym_data.json"):
        self.filepath = filepath

    def save(self, studio):
        os.makedirs(os.path.dirname(self.filepath), exist_ok=True)
        with open(self.filepath, "w") as f:
            json.dump(studio.to_dict(), f, indent=4)

    def load(self):
        if not os.path.exists(self.filepath):
            return GymStudio()
        try:
            with open(self.filepath, "r") as f:
                content = f.read().strip()
                if not content:
                    return GymStudio()
                return GymStudio.from_dict(json.loads(content))
        except json.JSONDecodeError:
            return GymStudio()