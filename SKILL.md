---
name: skills-manager
description: 管理本机 Codex Skills 的本地注册表和可视化网页。只要用户提到 Skills 管理、查看已安装技能、同步新技能、打开 Skills 管理界面、更新技能管理网页、修改这个管理系统，就使用本 Skill。它支持启动/打开本地界面、同步本地 SKILL.md、查询技能用法和来源，并可直接修改管理系统前端。
compatibility: 需要 macOS、Python 3、可访问本地文件系统；可视化界面运行在 http://localhost:4173。
---

# Skills Manager

这是本机 Skills 管理系统的操作规范。项目目录固定为：

`/Users/gusu/Desktop/代码集合/skills管理系统`

## 任务路由

- 用户说“打开/启动 Skills 管理界面”：运行 `scripts/start.py`。它会启动本地服务（若尚未运行）并打开浏览器。
- 用户说“同步/刷新/更新 Skills 数据”：运行 `scripts/sync.py`，确认扫描结果后告知数量。
- 用户说“查看某个 Skill 的用法/来源”：先同步，再从管理界面或对应 `SKILL.md` 中读取内容；不要凭空编写用法。
- 用户说“修改/增加/优化管理网页”：直接修改项目目录中的 `index.html`、`style.css`、`app.js` 或 `server.py`，完成后运行语法/接口检查，并说明改动。
- 用户说“新增一个 Skill”：优先写入 `~/.codex/skills/<skill-name>/SKILL.md`，必要时添加 `scripts/` 或 `references/`，然后同步管理界面。

## 同步范围

网页服务会扫描以下目录中的 `SKILL.md`：

- `~/.codex/skills`
- `~/.agents/skills`
- `~/.codex/plugins/cache`

Skill 名称、描述、安装路径、修改时间和来源 URL 以 `SKILL.md` 的实际内容为准。来源 URL 只在文件中声明时展示；未声明时标记为本地技能包，不要猜测项目地址。

## 验证要求

修改网页后至少执行：

```bash
node --check /Users/gusu/Desktop/代码集合/skills管理系统/app.js
curl -s http://127.0.0.1:4173/api/skills
```

如果本地服务未启动，先运行 `scripts/start.py`。涉及打开浏览器时使用 macOS 的 `open` 命令；不要删除或覆盖用户未要求处理的 Skill 文件。

## 常用自然语言

- “帮我打开 Skills 管理系统”
- “同步一下刚安装的 Skills”
- “这个 Skill 怎么用，原项目地址是什么？”
- “给 Skills 管理网页加一个按来源筛选”
- “把 Skills 管理系统改成自动启动”
