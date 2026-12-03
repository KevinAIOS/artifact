# Artifact

**Artifact = Name + Reference：让任何人类或 AI 都能指向同一个工作对象。**

[English](README.md) · [中文全文](docs/artifact-intro.zh-CN.md) · [Read the essay](docs/artifact-intro.en.md)

![同一篇文章，在两种系统里](docs/images/main-figure-zh.png)

今天的 Agent 系统只有日志，没有表。Agent 产出的一切都按时间排在对话里：一个标题是「第三轮回复里的第二行」，一句反馈说的是紧挨着它的上一轮。会话一结束，就很难再指回那件工作。Artifact 给每一件工作一个稳定的身份，让 Agent、人和现实世界的信号都能指向同一个对象。

本仓库是一个给 Claude Code、Codex 用的 Agent skill，附带一个小 CLI 和一个 MCP server。

## 快速开始

```bash
git clone https://github.com/KevinAIOS/artifact.git
cd artifact && bash scripts/install.sh
export PATH="$HOME/.local/bin:$PATH"
```

重启 Claude Code 或 Codex，然后把这段话发给你的 Agent：

```text
读一遍这个项目的历史：聊天记录、文件、提交记录，能看到的都看。
列出里面值得被单独管理的东西，也就是可以作为 Artifact 的对象。
每一个给出名字、一个稳定的引用（路径、URL、ID，或 art:// 占位），并建议一个类。
先不要创建，把清单给我看。
```

## Artifact 是什么

- **只需要 Name + Reference。** Name 是人和模型怎么称呼它；Reference 是以后怎么稳定地找回同一个它：路径、URL、ID、一段内容范围，或 `art://` 占位。
- **可实可虚。** 实的 Artifact 有可解析的内容；虚的指向模型生成不出来的东西，比如一个账号、一个联系人，先占位，有了真实地址再绑上。
- **事前、事中、事后都能介入。** 对象可以在存在之前就有身份，可以边做边归类，也可以事后从记录和文件里认出来。不要求先登记才能干活。
- **性质开放。** 类和信号最常用，但都不是必需的。状态、负责人、版本、成本，按你的领域自己挂。类是挂在 Artifact 上的性质，不是 Artifact 本身。
- **不需要运行时。** 它是对象抽象，不是执行引擎，用现有的文件、数据库、MCP、日志就能实现。

完整论述见文章：[中文](docs/artifact-intro.zh-CN.md) · [English](docs/artifact-intro.en.md)。

## 工具

| 工具 | 作用 |
|------|------|
| `upsert_artifact` | 建或改 Name + Reference（省略 reference 则生成 `art://<uuid>`） |
| `resolve_artifact` | 按引用、名字或 id 找回 |
| `attach_ontology` | 挂或改性质（类、信号，或任何你需要的） |
| `query_artifacts` | 按名字、引用或性质检索 |
| `list_classes` | 类名短清单，供每轮注入 |

每轮常驻上下文的只有类名清单，具体对象按需查询。

## CLI

```text
artifact [--store PATH] [--project] upsert  --name NAME [--reference REF]
artifact [--store PATH] [--project] resolve --reference REF | --name NAME | --id ID
artifact [--store PATH] [--project] attach  --reference REF --key KEY --value VALUE
artifact [--store PATH] [--project] query   [--name N] [--reference R] [--class C] [--key K] [--value V]
artifact [--store PATH] [--project] classes [--inject] [--plain]
artifact hook-standing [--prefix DIR] [--path FILE] [--dry-run]
```

示例：

```bash
artifact --project upsert --name "发布帖" --reference art://launch-post
artifact --project attach --reference art://launch-post --key class --value 帖子
artifact --project classes --inject
```

### 数据存在哪

1. `--store PATH`
2. 环境变量 `ARTIFACT_STORE`
3. `./.artifact/store.json`（已存在，或使用 `--project`／`ARTIFACT_PROJECT=1`）
4. `~/.artifact/store.json`

store 就是一个 JSON 文件，不需要服务器或数据库。

## MCP

```bash
ARTIFACT_PROJECT=1 python3 mcp/server.py
# 或
ARTIFACT_STORE=/path/to/store.json python3 mcp/server.py
```

只用 Python 标准库，支持 Content-Length 帧和按行 JSON，提供上面五个工具。

## 安装脚本会做什么

- 把 skill 拷到 `~/.claude/skills/artifact` 和 `~/.agents/skills/artifact`，包拷到 `~/.local/share/artifact-skill`，CLI 装到 `~/.local/bin`。
- 加 `--write-snippets` 时，在 `~/.claude/CLAUDE.md` 和 `~/.agents/AGENTS.md` 写入带标记的片段，每轮注入类名清单。
- 除此之外什么都不改：不会动你已有的 `CLAUDE.md`／`AGENTS.md`。想要任务申报约定（每项工作对应一个类为 `task` 的 Artifact），安装时加 `--hook-standing`，或之后运行 `artifact hook-standing`。带标记，可重复执行。

各表面说明：[Claude Code](harness/claude-code.md) · [Codex](harness/codex.md)

## 仓库结构

```
SKILL.md                         Agent 读取的 skill 正文
references/product-layer.md      类／信号配方，按需加载
references/task-declaration.md   任务申报约定
scripts/install.sh               本地安装
scripts/artifact_cli.py          CLI
scripts/harness_inject.py        每轮类名清单
scripts/hook_standing.py         把约定写入常驻文件
mcp/server.py                    MCP stdio server
harness/                         各表面说明
store/schema.json                空 store
docs/                            文章（中／英）与配图
```

## 状态

早期但可用：CLI、MCP server、项目 store、安装挂钩已跑通。从平台实时拉取信号交给 Agent 和你自己的工具；每轮自动注入依赖宿主 harness。

## License

MIT
