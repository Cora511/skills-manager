# Skills Manager

一个用于管理本机 Codex Skills 的 Skill 包。它把“查看已安装技能、同步技能信息、查询技能用法、启动本地管理界面”等操作整理成统一的工作规范，并提供两个辅助脚本。

## 功能概览

- 识别本机 Codex Skills 的常用安装位置。
- 同步并查看本地 `SKILL.md` 的名称、描述、路径、修改时间和来源。
- 通过自然语言指导 AI 打开 Skills 管理界面、刷新技能数据或查询某个 Skill 的用法。
- 提供 `start.py` 和 `sync.py`，分别用于启动本地界面和检查同步结果。

## 目录结构

```text
skills-manager/
├── SKILL.md                 # 给 Codex/兼容 Agent 使用的技能说明
├── README.md                # 本使用教程
└── scripts/
    ├── start.py             # 启动本地 Skills 管理界面
    └── sync.py              # 读取接口并输出同步统计
```

> 注意：本仓库只包含 Skill 包。原本的可视化网页文件（`server.py`、`index.html`、`app.js`、`style.css`）位于本地项目的上一级目录，不在本仓库中。如果你要在另一台电脑完整运行网页，需要同时复制或单独整理这些网页文件。

## 环境要求

- macOS
- Python 3
- Codex 或其他支持 `SKILL.md` 规范的 Agent
- 如果要使用网页界面，需要本地网页服务监听 `http://127.0.0.1:4173`

## 安装到 Codex

推荐将仓库克隆到 Codex Skills 目录：

```bash
mkdir -p ~/.codex/skills
git clone git@github.com:Cora511/skills-manager.git ~/.codex/skills/skills-manager
```

如果目录已经存在，使用：

```bash
git -C ~/.codex/skills/skills-manager pull
```

安装后确认文件存在：

```bash
test -f ~/.codex/skills/skills-manager/SKILL.md && echo "skills-manager 安装成功"
```

安装到 `~/.agents/skills/skills-manager` 也可以，但要确保当前 Agent 会扫描该目录。

## 使用方式

安装后，可以直接对 Agent 说：

```text
打开 Skills 管理界面
```

```text
同步一下刚安装的 Skills
```

```text
查看 frontend-design 这个 Skill 怎么用，以及它的来源
```

```text
给 Skills 管理网页增加按来源筛选
```

Agent 会根据 `SKILL.md` 中的任务路由选择对应操作。查询某个 Skill 时，应先同步，再读取该 Skill 实际的 `SKILL.md`，这样得到的用法和来源来自本机真实文件，而不是凭空推测。

## 手动启动本地界面

### 方式一：使用 Skill 脚本

```bash
cd /Users/gusu/Desktop/代码集合/skills管理系统
python3 skills-manager/scripts/start.py
```

脚本会检查 `http://127.0.0.1:4173/api/skills` 是否已经可用；如果服务未启动，会尝试启动上一级目录中的 `server.py`，然后打开浏览器。

### 方式二：直接启动服务

```bash
cd /Users/gusu/Desktop/代码集合/skills管理系统
python3 server.py
```

然后访问：

```text
http://127.0.0.1:4173
```

## 同步与验证

服务启动后运行：

```bash
cd /Users/gusu/Desktop/代码集合/skills管理系统
python3 skills-manager/scripts/sync.py
```

成功时会输出已发现的 Skill 数量，以及其中包含来源链接的数量。

也可以直接检查接口：

```bash
curl -s http://127.0.0.1:4173/api/skills
```

返回结果应包含 `skills` 数组。每个 Skill 的信息应以实际 `SKILL.md` 为准，常见字段包括名称、描述、路径、修改时间和来源 URL。

## 本机扫描范围

网页服务默认扫描：

- `~/.codex/skills`
- `~/.agents/skills`
- `~/.codex/plugins/cache`

如果某个 Skill 不显示，请依次检查：

1. 目录是否位于上述扫描范围。
2. 文件名是否严格为 `SKILL.md`。
3. YAML frontmatter 是否格式正确。
4. 服务是否已重新同步或重启。

## 新增或修改 Skill

新增 Skill 的基本结构：

```text
~/.codex/skills/my-skill/
└── SKILL.md
```

`SKILL.md` 至少应包含：

```markdown
---
name: my-skill
description: 用一句话说明这个 Skill 什么时候使用
---

# My Skill

这里写详细的操作规则。
```

保存后重新启动服务或执行同步，再在网页中检查是否出现。

## 常见问题

### 运行 `start.py` 后没有打开网页

先确认上一级项目中存在 `server.py`，再手动执行：

```bash
cd /Users/gusu/Desktop/代码集合/skills管理系统
python3 server.py
```

如果端口被占用，检查 4173 端口对应的进程，或修改网页服务和脚本中的端口配置，使两者保持一致。

### 新 Skill 没有出现

确认 Skill 目录位于扫描范围，并且文件名为大写的 `SKILL.md`。然后访问 `/api/skills` 检查服务端是否已经扫描到它。

### 克隆仓库后脚本路径不适用

当前脚本是为本机项目布局编写的，默认依赖：

```text
/Users/gusu/Desktop/代码集合/skills管理系统/server.py
```

如果你把仓库安装到其他电脑，请将 `scripts/start.py` 中的 `PROJECT` 改为网页项目根目录，或把网页服务文件整理到同一个可移植项目中。

### 如何确认 Skill 的真实来源

打开对应的 `SKILL.md`，查看 frontmatter 或正文中声明的来源 URL。没有声明来源时，管理界面会将它视为本地技能包，不应根据名称猜测 GitHub 地址。

## 开发检查

修改网页代码后，在项目根目录执行：

```bash
node --check app.js
curl -s http://127.0.0.1:4173/api/skills
```

修改本 Skill 的 Python 脚本后，可执行：

```bash
python3 -m py_compile skills-manager/scripts/start.py skills-manager/scripts/sync.py
```

## 贡献流程

```bash
git clone git@github.com:Cora511/skills-manager.git
cd skills-manager
# 修改文件
git add .
git commit -m "Improve skills manager documentation"
git push
```

提交前请确认没有把 `.env`、API key、token、密码、私钥或 Python 缓存文件加入仓库。

## 许可

当前仓库未声明特定开源许可证。若要允许他人明确地复制、修改和分发，请后续添加 `LICENSE` 文件。
