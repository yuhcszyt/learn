"""
任务模块测试
"""

import unittest
from datetime import datetime, timedelta
from todo_cli.task import Task, Priority, Status


class TestTask(unittest.TestCase):
    """测试 Task 类"""
    
    def test_task_creation(self):
        """测试任务创建"""
        task = Task(
            id=1,
            title="测试任务",
            description="这是一个测试",
            priority=Priority.HIGH,
            category="测试"
        )
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "测试任务")
        self.assertEqual(task.priority, Priority.HIGH)
        self.assertEqual(task.status, Status.PENDING)
    
    def test_task_complete(self):
        """测试完成任务"""
        task = Task(id=1, title="测试")
        
        self.assertEqual(task.status, Status.PENDING)
        self.assertIsNone(task.completed_at)
        
        task.complete()
        
        self.assertEqual(task.status, Status.COMPLETED)
        self.assertIsNotNone(task.completed_at)
    
    def test_task_reopen(self):
        """测试重新打开任务"""
        task = Task(id=1, title="测试")
        task.complete()
        
        task.reopen()
        
        self.assertEqual(task.status, Status.PENDING)
        self.assertIsNone(task.completed_at)
    
    def test_task_is_overdue(self):
        """测试逾期检测"""
        # 逾期的任务
        overdue_task = Task(
            id=1,
            title="逾期任务",
            due_date=datetime.now() - timedelta(days=1)
        )
        self.assertTrue(overdue_task.is_overdue())
        
        # 未逾期的任务
        future_task = Task(
            id=2,
            title="未来任务",
            due_date=datetime.now() + timedelta(days=1)
        )
        self.assertFalse(future_task.is_overdue())
        
        # 已完成的逾期任务不算逾期
        completed_overdue = Task(
            id=3,
            title="已完成逾期任务",
            due_date=datetime.now() - timedelta(days=1)
        )
        completed_overdue.complete()
        self.assertFalse(completed_overdue.is_overdue())
    
    def test_task_to_dict(self):
        """测试转换为字典"""
        task = Task(
            id=1,
            title="测试",
            priority=Priority.HIGH,
            category="工作"
        )
        
        data = task.to_dict()
        
        self.assertEqual(data["id"], 1)
        self.assertEqual(data["title"], "测试")
        self.assertEqual(data["priority"], "high")
        self.assertEqual(data["category"], "工作")
    
    def test_task_from_dict(self):
        """测试从字典创建"""
        data = {
            "id": 1,
            "title": "测试任务",
            "description": "描述",
            "priority": "medium",
            "status": "pending",
            "category": "默认",
            "created_at": datetime.now().isoformat(),
            "completed_at": None,
            "due_date": None,
            "tags": ["标签1", "标签2"]
        }
        
        task = Task.from_dict(data)
        
        self.assertEqual(task.id, 1)
        self.assertEqual(task.title, "测试任务")
        self.assertEqual(task.priority, Priority.MEDIUM)


if __name__ == "__main__":
    unittest.main()
