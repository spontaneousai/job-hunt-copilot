# Job Hunt Copilot

一个遵循开放 Agent Skills 目录结构的求职助手，用真实项目证据定制简历、重构项目叙事、生成面试讲稿并进行模拟面试。可用于 Claude、Codex，以及其他支持 `SKILL.md` 的 Agent 运行时。

[中文](#中文) | [English](#english)

## 中文

### 能做什么

| 功能 | 示例请求 | 输出 |
| --- | --- | --- |
| 简历定制 | `针对这个 JD 调整我的简历` | 定制简历、修改说明、证据缺口 |
| 求职信 | `基于我的经历写一封 cover letter` | 与 JD 对齐的求职信 |
| 项目叙事 | `从产品经理角度重构这个项目` | 简历 bullet 与 STAR 口述稿 |
| 项目讲稿 | `生成这个岗位的双语项目讲稿` | 中英文讲稿与可能追问 |
| 项目录入 | `把这些资料录入项目素材库` | 结构化项目 Markdown |
| 模拟面试 | `按这个 JD 模拟面试` | 单题交互与结束复盘 |

所有输出都必须来自候选人的简历、项目资料或当前对话，不会为了匹配 JD 编造指标和经历。

### 安装

#### Claude.ai

1. 下载仓库根目录的 `job-hunt-copilot.skill`。
2. 打开 Claude.ai 的 Settings -> Skills。
3. 选择 Install Skill 并上传文件。

#### Codex

让 Codex 执行：

```text
$skill-installer install job-hunt-copilot from https://github.com/spontaneousai/job-hunt-copilot
```

也可以把 `job-hunt-copilot/` 目录复制到个人的 `~/.codex/skills/`，或项目的 `.codex/skills/`。Codex 使用标准目录中的 `SKILL.md`，不需要解压 `.skill` 包。

#### 其他 Agent

把 `job-hunt-copilot/` 目录复制到该 Agent 配置的 Skills 目录。运行时需要支持以 `SKILL.md` 为入口的 Agent Skills；具体安装路径以对应产品文档为准。

### 快速开始

1. 调用 Skill 并指定素材库位置；本地文件型 Agent 可使用当前工作区的 `.job-hunt-copilot/`。
2. 让 Agent 根据 `assets/templates/` 初始化 `profile.md`、`resume.md` 和 `projects/`。
3. 填入个人档案、完整简历和至少两个项目。
4. 提供完整 JD，并说明需要简历、求职信、讲稿还是模拟面试。

示例：

```text
使用 job-hunt-copilot。素材库在 .job-hunt-copilot/，请针对下面的 JD 定制中文简历，并列出证据缺口：[粘贴 JD]
```

不支持持久化文件的聊天运行时可以直接上传素材文件；Skill 会返回更新后的 Markdown，由用户自行保留。

### 仓库结构

```text
job-hunt-copilot/
|-- SKILL.md
|-- agents/openai.yaml
|-- assets/templates/
`-- references/
scripts/package_skill.py
job-hunt-copilot.skill
```

源码目录是唯一维护入口，`.skill` 文件由打包脚本生成：

```bash
python scripts/package_skill.py
python scripts/package_skill.py --check
```

### 隐私与数据

素材库可能包含姓名、联系方式和未公开项目资料。Skill 默认只读取用户指定的本地目录或对话附件，不会主动上传到第三方服务。提交仓库代码时，不要把个人 `.job-hunt-copilot/` 目录加入版本控制。

## English

Job Hunt Copilot is an open, folder-based Agent Skill for evidence-grounded resume tailoring and interview preparation. It works with Claude, Codex, and other runtimes that support a `SKILL.md` entry point.

### Install

- **Claude.ai:** upload `job-hunt-copilot.skill` from the repository root in Settings -> Skills.
- **Codex:** ask `$skill-installer` to install the skill from this repository, or copy `job-hunt-copilot/` to `~/.codex/skills/` or a project's `.codex/skills/` directory.
- **Other agents:** copy `job-hunt-copilot/` to the product's configured skills directory.

### Use

Create a private material library from `assets/templates/`, then provide a complete job description:

```text
Use job-hunt-copilot with my library at .job-hunt-copilot/. Tailor my English resume to this JD and list unsupported requirements: [paste JD]
```

The skill preserves source facts, distinguishes individual from team contributions, and reports evidence gaps instead of inventing experience.

### Development

Edit the source under `job-hunt-copilot/`, rebuild the Claude package, and verify that the committed package is current:

```bash
python scripts/package_skill.py
python scripts/package_skill.py --check
```

MIT - contributions and issues are welcome.
