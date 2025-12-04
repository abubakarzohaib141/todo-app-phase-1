from datetime import datetime
from dataclasses import dataclass
from typing import Optional


@dataclass
class Todo:
    title: str
    id: Optional[int] = None
    description: str = ""
    completed: bool = False
    created_at: Optional[datetime] = None
    updated_at: Optional[datetime] = None

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "completed": self.completed,
            "created_at": self.created_at,
            "updated_at": self.updated_at
        }
