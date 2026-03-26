# Dev Setup

适合用 **Obsidian + Codex + OpenClaw** 协作写代码的基础约定。

## 推荐分工

- **Obsidian**：写需求、拆任务、记设计、沉淀决策
- **Codex**：负责具体编码、修改、重构、跑命令
- **OpenClaw**：做调度、跨工具衔接、文档整理、自动化辅助

## 目录约定

- `notes/`：Obsidian 主要内容
  - `inbox.md`：临时想法/待整理内容
  - `projects/`：项目笔记
  - `daily/`：开发日志
  - `decisions/`：架构/技术决策
- `templates/`：笔记模板
- `prompts/`：给 Codex / OpenClaw 的常用提示词
- `scratch/`：临时文件、实验记录

## 建议工作流

1. 在 `notes/projects/` 写清楚目标、约束、验收标准
2. 用 `prompts/codex-task.md` 把任务交给 Codex
3. 让 OpenClaw 负责：
   - 整理任务
   - 追踪变更
   - 补文档
   - 串联 Feishu / 网页 / 本地文件
4. 每做完一块，往 `notes/daily/` 或项目笔记里回写结果

## 小建议

- 代码和笔记放在同一个 git 仓库里，方便一起版本管理
- 需求、决策、实现分开写，不要全糊在一个文档里
- prompt 复用很值钱，常用的就沉淀到 `prompts/`
- 临时垃圾统一丢 `scratch/`，避免根目录越来越乱
