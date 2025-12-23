项目 1：命令行 Todo / 任务管理工具

项目定位：
用 Python 写一个你“真的会用、也能持续扩展”的 CLI 工具
为后续 AI / Agent / 自动化工具打基础

一、项目目标（你完成后应达到的状态）

完成本项目后，你应该能够：

独立写一个 可执行的 Python 命令行工具

理解一个标准 Python 项目的：

目录结构

模块拆分

入口文件

熟练掌握：

文件读写（JSON）

基础数据结构

命令行参数解析

错误处理

二、功能需求（Functional Requirements）
1️⃣ 添加任务

命令示例

python todo.py add "学习 Python 基础"


行为

创建一个新任务

自动生成唯一 ID

默认状态为 pending

记录创建时间

2️⃣ 查看任务列表

命令示例

python todo.py list
python todo.py list --all
python todo.py list --done
python todo.py list --pending


行为

默认只显示未完成任务

支持按状态筛选

输出格式清晰、可读

3️⃣ 完成任务

命令示例

python todo.py done 3


行为

根据 ID 标记任务为完成

记录完成时间

若 ID 不存在，给出明确错误提示

4️⃣ 删除任务（可选但强烈建议）
python todo.py delete 2

三、数据结构设计（必须遵守）
任务结构（单条）
{
  "id": 1,
  "title": "学习 Python 基础",
  "status": "pending",
  "created_at": "2025-01-01 10:00:00",
  "completed_at": null
}

存储方式

本地文件：data/todos.json

不使用数据库

若文件不存在，程序需自动创建

四、非功能性要求（非常重要）
1️⃣ 项目结构（必须一致）
todo-cli/
├── todo.py                # 程序入口
├── core/
│   ├── __init__.py
│   ├── manager.py         # 任务核心逻辑
│   └── storage.py         # 文件读写
├── models/
│   ├── __init__.py
│   └── task.py            # Task 数据模型
├── data/
│   └── todos.json         # 数据文件
├── README.md
└── requirements.txt       # 可为空


❗这是“工程化思维”的关键训练点

2️⃣ 错误处理

你需要显式处理以下情况：

文件不存在

JSON 解析失败

用户输入非法 ID

命令参数错误

3️⃣ 输出示例（参考）
[1] 学习 Python 基础  | pending | 2025-01-01
[2] 阅读 FastAPI 文档 | done    | 2025-01-02

五、技术约束（请严格遵守）

Python ≥ 3.9

只用标准库

禁止使用第三方 Todo 库

必须使用函数 / 类封装逻辑

禁止所有代码写在一个文件里

六、验收标准（自检清单）

完成后，请逐条检查：

 能正常 add / list / done

 关闭程序后数据不会丢失

 输入错误参数不会直接崩溃

 README.md 写清楚如何使用

 每个模块只做一件事