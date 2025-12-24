from typing import Optional
from datetime import datetime


class Task:
    STATUS_PENDING = "pending"
    STATUS_DONE = "done"

    def __init__(
        self,
        task_id: int,
        title: str,
        status: str = STATUS_PENDING,
        created_at: Optional[str] = None,
        completed_at: Optional[str] = None,
    ):
        self.id = task_id
        self.title = title
        self.status = status
        self.created_at = created_at or datetime.now().isoformat()
        self.completed_at = completed_at

    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        return cls(
            task_id=data["id"],
            title=data["title"],
            status=data["status"],
            created_at=data.get("created_at"),
            completed_at=data.get("completed_at"),
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "title": self.title,
            "status": self.status,
            "created_at": self.created_at,
            "completed_at": self.completed_at,
        }

    def mark_done(self):
        self.status = self.STATUS_DONE
        self.completed_at = datetime.now().isoformat()
