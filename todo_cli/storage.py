"""
数据存储模块
"""

import json
import os
from typing import List
from pathlib import Path
from .task import Task


class TaskStorage:
    """任务数据存储类"""
    
    def __init__(self, data_file: str = None):
        """
        初始化存储
        
        Args:
            data_file: 数据文件路径，默认使用用户目录下的 .todo-cli/data.json
        """
        if data_file is None:
            home_dir = Path.home()
            data_dir = home_dir / ".todo-cli"
            data_dir.mkdir(exist_ok=True)
            self.data_file = data_dir / "data.json"
        else:
            self.data_file = Path(data_file)
            self.data_file.parent.mkdir(parents=True, exist_ok=True)
    
    def load(self) -> List[Task]:
        """
        加载所有任务
        
        Returns:
            任务列表
        """
        if not self.data_file.exists():
            return []
        
        try:
            with open(self.data_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return [Task.from_dict(task_data) for task_data in data.get("tasks", [])]
        except (json.JSONDecodeError, KeyError) as e:
            print(f"⚠️ 读取数据文件失败: {e}")
            return []
    
    def save(self, tasks: List[Task]):
        """
        保存所有任务
        
        Args:
            tasks: 任务列表
        """
        data = {
            "version": "1.0",
            "tasks": [task.to_dict() for task in tasks]
        }
        
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    def export(self, filepath: str, tasks: List[Task]):
        """
        导出任务到指定文件
        
        Args:
            filepath: 导出文件路径
            tasks: 要导出的任务列表
        """
        export_path = Path(filepath)
        data = {
            "version": "1.0",
            "exported_at": TaskStorage._now_iso(),
            "tasks": [task.to_dict() for task in tasks]
        }
        
        with open(export_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
        
        print(f"✅ 已导出 {len(tasks)} 个任务到: {export_path}")
    
    def import_tasks(self, filepath: str) -> List[Task]:
        """
        从文件导入任务
        
        Args:
            filepath: 导入文件路径
            
        Returns:
            导入的任务列表
        """
        import_path = Path(filepath)
        
        if not import_path.exists():
            raise FileNotFoundError(f"文件不存在: {filepath}")
        
        with open(import_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
            tasks = [Task.from_dict(task_data) for task_data in data.get("tasks", [])]
        
        print(f"✅ 已导入 {len(tasks)} 个任务")
        return tasks
    
    @staticmethod
    def _now_iso() -> str:
        """获取当前时间的 ISO 格式字符串"""
        from datetime import datetime
        return datetime.now().isoformat()
