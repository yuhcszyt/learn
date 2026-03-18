"""
命令行接口
"""

import click
from datetime import datetime
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich import box

from .manager import TaskManager
from .task import Priority, Status


console = Console()


def get_manager() -> TaskManager:
    """获取任务管理器实例"""
    return TaskManager()


@click.group()
@click.version_option(version="1.0.0")
def cli():
    """Todo CLI - 命令行待办事项管理工具"""
    pass


@cli.command()
@click.argument("title")
@click.option("--description", "-d", default="", help="任务描述")
@click.option("--priority", "-p", 
              type=click.Choice(["low", "medium", "high"]),
              default="medium",
              help="优先级 (low/medium/high)")
@click.option("--category", "-c", default="default", help="任务分类")
@click.option("--due", help="截止日期 (格式: YYYY-MM-DD)")
@click.option("--tags", "-t", help="标签 (逗号分隔)")
def add(title, description, priority, category, due, tags):
    """添加新任务"""
    manager = get_manager()
    
    # 解析截止日期
    due_date = None
    if due:
        try:
            due_date = datetime.strptime(due, "%Y-%m-%d")
        except ValueError:
            console.print("[red]❌ 日期格式错误，请使用 YYYY-MM-DD 格式[/red]")
            return
    
    # 解析标签
    tag_list = [t.strip() for t in tags.split(",")] if tags else []
    
    # 创建任务
    priority_enum = Priority(priority)
    task = manager.add(
        title=title,
        description=description,
        priority=priority_enum,
        category=category,
        due_date=due_date,
        tags=tag_list
    )
    
    console.print(f"[green]✅ 任务已添加: {task.title} (ID: {task.id})[/green]")


@cli.command(name="list")
@click.option("--status", "-s",
              type=click.Choice(["pending", "completed"]),
              help="按状态筛选")
@click.option("--category", "-c", help="按分类筛选")
@click.option("--priority", "-p",
              type=click.Choice(["low", "medium", "high"]),
              help="按优先级筛选")
@click.option("--all", "show_all", is_flag=True, help="显示所有任务")
def list_tasks(status, category, priority, show_all):
    """列出任务"""
    manager = get_manager()
    
    # 转换参数
    status_enum = Status(status) if status else None
    priority_enum = Priority(priority) if priority else None
    
    # 获取任务列表
    tasks = manager.list(
        status=status_enum,
        category=category,
        priority=priority_enum,
        show_all=show_all
    )
    
    if not tasks:
        console.print("[yellow]📭 没有找到任务[/yellow]")
        return
    
    # 创建表格
    table = Table(
        title="📋 任务列表",
        box=box.ROUNDED,
        show_header=True,
        header_style="bold cyan"
    )
    
    table.add_column("ID", style="dim", width=4)
    table.add_column("状态", width=4)
    table.add_column("优先级", width=6)
    table.add_column("标题", min_width=20)
    table.add_column("分类", width=10)
    table.add_column("截止日期", width=12)
    
    for task in tasks:
        # 状态图标
        status_icon = "✅" if task.status == Status.COMPLETED else "⏳"
        
        # 优先级样式
        priority_style = {
            Priority.LOW: "blue",
            Priority.MEDIUM: "yellow",
            Priority.HIGH: "red"
        }.get(task.priority, "white")
        priority_text = f"[{priority_style}]{task.priority.value}[/{priority_style}]"
        
        # 标题样式（逾期标红）
        title_text = task.title
        if task.is_overdue():
            title_text = f"[red]⚠️ {task.title}[/red]"
        elif task.status == Status.COMPLETED:
            title_text = f"[dim]{task.title}[/dim]"
        
        # 截止日期
        due_text = task.due_date.strftime("%Y-%m-%d") if task.due_date else "-"
        if task.is_overdue():
            due_text = f"[red]{due_text}[/red]"
        
        table.add_row(
            str(task.id),
            status_icon,
            priority_text,
            title_text,
            task.category,
            due_text
        )
    
    console.print(table)
    
    # 显示统计
    stats = manager.get_stats()
    console.print(f"\n[dim]总计: {stats['total']} | 待办: {stats['pending']} | 完成: {stats['completed']} | 逾期: {stats['overdue']}[/dim]")


@cli.command()
@click.argument("task_id", type=int)
def done(task_id):
    """完成任务"""
    manager = get_manager()
    
    if manager.complete(task_id):
        console.print(f"[green]✅ 任务 {task_id} 已完成[/green]")
    else:
        console.print(f"[red]❌ 任务 {task_id} 不存在[/red]")


@cli.command()
@click.argument("task_id", type=int)
def reopen(task_id):
    """重新打开任务"""
    manager = get_manager()
    
    if manager.reopen(task_id):
        console.print(f"[green]✅ 任务 {task_id} 已重新打开[/green]")
    else:
        console.print(f"[red]❌ 任务 {task_id} 不存在[/red]")


@cli.command()
@click.argument("task_id", type=int)
@click.confirmation_option(prompt="确定要删除这个任务吗？")
def delete(task_id):
    """删除任务"""
    manager = get_manager()
    
    if manager.delete(task_id):
        console.print(f"[green]✅ 任务 {task_id} 已删除[/green]")
    else:
        console.print(f"[red]❌ 任务 {task_id} 不存在[/red]")


@cli.command()
@click.argument("keyword")
def search(keyword):
    """搜索任务"""
    manager = get_manager()
    tasks = manager.search(keyword)
    
    if not tasks:
        console.print(f"[yellow]🔍 没有找到包含 '{keyword}' 的任务[/yellow]")
        return
    
    console.print(f"\n[bold]🔍 搜索结果: {len(tasks)} 个任务[/bold]\n")
    
    for task in tasks:
        status = "✅ 已完成" if task.status == Status.COMPLETED else "⏳ 待办"
        console.print(f"[{task.id}] {status} | {task.title}")


@cli.command()
def stats():
    """显示统计信息"""
    manager = get_manager()
    stats = manager.get_stats()
    categories = manager.get_categories()
    
    # 创建统计面板
    content = f"""
[bold]任务统计[/bold]

总任务数: {stats['total']}
待办任务: {stats['pending']}
已完成: {stats['completed']}
逾期任务: {stats['overdue']}

[bold]分类[/bold]
{', '.join(categories) if categories else '无'}
    """
    
    panel = Panel(content, title="📊 统计", border_style="cyan")
    console.print(panel)


@cli.command()
@click.confirmation_option(prompt="确定要清除所有已完成的任务吗？")
def clear():
    """清除已完成的任务"""
    manager = get_manager()
    count = manager.clear_completed()
    
    if count > 0:
        console.print(f"[green]✅ 已清除 {count} 个已完成的任务[/green]")
    else:
        console.print("[yellow]📭 没有已完成的任务需要清除[/yellow]")


def main():
    """程序入口"""
    cli()


if __name__ == "__main__":
    main()
