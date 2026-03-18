"""
任务管理器
"""

from typing import List, Optional
from datetime import datetime
from .task import Task, Priority, Status
from .storage import TaskStorage


class TaskManager:
    """任务管理器"""
    
    def __init__(self, storage: TaskStorage = None):
        """
        初始化任务管理器
        
        Args:
            storage: 存储实例，默认创建新实例
        """
        self.storage = storage or TaskStorage()
        self._tasks: List[Task] = []
        self._load()
    
    def _load(self):
        """从存储加载任务"""
        self._tasks = self.storage.load()
    
    def _save(self):
        """保存任务到存储"""
        self.storage.save(self._tasks)
    
    def _get_next_id(self) -> int:
        """获取下一个任务 ID"""
        if not self._tasks:
            return 1
        return max(task.id for task in self._tasks) + 1
    
    def add(
        self,
        title: str,
        description: str = "",
        priority: Priority = Priority.MEDIUM,
        category: str = "default",
        due_date: Optional[datetime] = None,
        tags: List[str] = None
    ) -> Task:
        """
        添加新任务
        
        Args:
            title: 任务标题
            description: 任务描述
            priority: 优先级
            category: 分类
            due_date: 截止日期
            tags: 标签列表
            
        Returns:
            创建的任务
        """
        task = Task(
            id=self._get_next_id(),
            title=title,
            description=description,
            priority=priority,
            category=category,
            due_date=due_date,
            tags=tags or []
        )
        
        self._tasks.append(task)
        self._save()
        return task
    
    def get(self, task_id: int) -> Optional[Task]:
        """
        获取指定任务
        
        Args:
            task_id: 任务 ID
            
        Returns:
            任务对象，不存在返回 None
        """
        for task in self._tasks:
            if task.id == task_id:
                return task
        return None
    
    def list(
        self,
        status: Optional[Status] = None,
        category: Optional[str] = None,
        priority: Optional[Priority] = None,
        show_all: bool = False
    ) -> List[Task]:
        """
        获取任务列表
        
        Args:
            status: 按状态筛选
            category: 按分类筛选
            priority: 按优先级筛选
            show_all: 是否显示所有任务（包括已完成的）
            
        Returns:
            符合条件的任务列表
        """
        tasks = self._tasks.copy()
        
        # 默认不显示已完成的任务
        if not show_all and status is None:
            tasks = [t for t in tasks if t.status == Status.PENDING]
        elif status:
            tasks = [t for t in tasks if t.status == status]
        
        if category:
            tasks = [t for t in tasks if t.category == category]
        
        if priority:
            tasks = [t for t in tasks if t.priority == priority]
        
        # 按优先级和创建时间排序
        priority_order = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
        tasks.sort(key=lambda t: (priority_order.get(t.priority, 1), t.created_at))
        
        return tasks
    
    def complete(self, task_id: int) -> bool:
        """
        完成任务
        
        Args:
            task_id: 任务 ID
            
        Returns:
            是否成功
        """
        task = self.get(task_id)
        if task:
            task.complete()
            self._save()
            return True
        return False
    
    def reopen(self, task_id: int) -> bool:
        """
        重新打开任务
        
        Args:
            task_id: 任务 ID
            
        Returns:
            是否成功
        """
        task = self.get(task_id)
        if task:
            task.reopen()
            self._save()
            return True
        return False
    
    def delete(self, task_id: int) -> bool:
        """
        删除任务
        
        Args:
            task_id: 任务 ID
            
        Returns:
            是否成功
        """
        task = self.get(task_id)
        if task:
            self._tasks.remove(task)
            self._save()
            return True
        return False
    
    def search(self, keyword: str) -> List[Task]:
        """
        搜索任务
        
        Args:
            keyword: 关键词
            
        Returns:
            匹配的任务列表
        """
        keyword = keyword.lower()
        results = []
        
        for task in self._tasks:
            if (keyword in task.title.lower() or
                keyword in task.description.lower() or
                keyword in task.category.lower() or
                any(keyword in tag.lower() for tag in task.tags)):
                results.append(task)
        
        return results
    
    def get_categories(self) -> List[str]:
        """获取所有分类"""
        categories = set(task.category for task in self._tasks)
        return sorted(list(categories))
    
    def get_stats(self) -> dict:
        """获取统计信息"""
        total = len(self._tasks)
        pending = len([t for t in self._tasks if t.status == Status.PENDING])
        completed = len([t for t in self._tasks if t.status == Status.COMPLETED])
        overdue = len([t for t in self._tasks if t.is_overdue()])
        
        return {
            "total": total,
            "pending": pending,
            "completed": completed,
            "overdue": overdue
        }
    
    def clear_completed(self) -> int:
        """
        清除已完成的任务
        
        Returns:
            清除的任务数量
        """
        completed_tasks = [t for t in self._tasks if t.status == Status.COMPLETED]
        count = len(completed_tasks)
        
        for task in completed_tasks:
            self._tasks.remove(task)
        
        if count > 0:
            self._save()
        
        return count
