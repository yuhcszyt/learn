"""
任务模型定义
"""

from dataclasses import dataclass, field, asdict
from datetime import datetime
from enum import Enum
from typing import Optional
import json


class Priority(Enum):
    """任务优先级"""
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    
    def __str__(self):
        return self.value


class Status(Enum):
    """任务状态"""
    PENDING = "pending"
    COMPLETED = "completed"
    
    def __str__(self):
        return self.value


@dataclass
class Task:
    """任务数据类"""
    
    id: int
    title: str
    description: str = ""
    priority: Priority = Priority.MEDIUM
    status: Status = Status.PENDING
    category: str = "default"
    created_at: datetime = field(default_factory=datetime.now)
    completed_at: Optional[datetime] = None
    due_date: Optional[datetime] = None
    tags: list = field(default_factory=list)
    
    def complete(self):
        """标记任务为完成"""
        self.status = Status.COMPLETED
        self.completed_at = datetime.now()
    
    def reopen(self):
        """重新打开任务"""
        self.status = Status.PENDING
        self.completed_at = None
    
    def is_overdue(self) -> bool:
        """检查任务是否逾期"""
        if self.due_date and self.status == Status.PENDING:
            return datetime.now() > self.due_date
        return False
    
    def to_dict(self) -> dict:
        """转换为字典"""
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority.value,
            "status": self.status.value,
            "category": self.category,
            "created_at": self.created_at.isoformat(),
            "completed_at": self.completed_at.isoformat() if self.completed_at else None,
            "due_date": self.due_date.isoformat() if self.due_date else None,
            "tags": self.tags,
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> "Task":
        """从字典创建任务"""
        return cls(
            id=data["id"],
            title=data["title"],
            description=data.get("description", ""),
            priority=Priority(data.get("priority", "medium")),
            status=Status(data.get("status", "pending")),
            category=data.get("category", "default"),
            created_at=datetime.fromisoformat(data["created_at"]),
            completed_at=datetime.fromisoformat(data["completed_at"]) if data.get("completed_at") else None,
            due_date=datetime.fromisoformat(data["due_date"]) if data.get("due_date") else None,
            tags=data.get("tags", []),
        )
    
    def __str__(self) -> str:
        status_icon = "✅" if self.status == Status.COMPLETED else "⏳"
        priority_icon = {"low": "🔵", "medium": "🟡", "high": "🔴"}.get(self.priority.value, "⚪")
        overdue = "⚠️ 逾期" if self.is_overdue() else ""
        return f"{status_icon} [{self.id}] {priority_icon} {self.title} {overdue}"
