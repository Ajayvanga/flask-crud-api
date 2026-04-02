from datetime import datetime, timezone
from app import db


class Task(db.Model):
    __tablename__ = "tasks"

    id          = db.Column(db.Integer, primary_key=True)
    title       = db.Column(db.String(120), nullable=False)
    description = db.Column(db.Text, nullable=True)
    status      = db.Column(db.String(20), nullable=False, default="pending")
    priority    = db.Column(db.String(10), nullable=False, default="medium")
    created_at  = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))
    updated_at  = db.Column(
        db.DateTime,
        default=lambda: datetime.now(timezone.utc),
        onupdate=lambda: datetime.now(timezone.utc),
    )

    VALID_STATUSES   = {"pending", "in_progress", "completed"}
    VALID_PRIORITIES = {"low", "medium", "high"}

    def to_dict(self):
        return {
            "id":          self.id,
            "title":       self.title,
            "description": self.description,
            "status":      self.status,
            "priority":    self.priority,
            "created_at":  self.created_at.isoformat(),
            "updated_at":  self.updated_at.isoformat(),
        }

    def __repr__(self):
        return f"<Task {self.id}: {self.title}>"