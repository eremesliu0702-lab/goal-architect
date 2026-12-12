# Goal Architect

给 Agent 一句还没想清楚的需求，拿到一份可以直接交给它做、也能判断它做没做对的任务说明。

比如你说“把项目修到能启动”，它会把“按原来的方式启动，打开首页，重启后仍可访问”写进验收条件。只跑通几个测试，不算修好了。

<br>

## 安装

首次安装（macOS / Linux，需 Git），在终端运行：

```bash
git clone https://github.com/qianhe-ai/goal-architect.git ~/.agents/skills/goal-architect
```

如果之前用 Git 装过，在原安装目录运行 `git pull --ff-only` 即可。旧版装在 `~/.codex/skills/goal-architect` 的用户不需要再装一份。手动安装的旧版请先备份再替换。

安装后就可以直接调用 `$goal-architect`。如果 Codex 没显示它，重启后再试。希望它在复杂任务中主动介入，可以选配下方的 [AGENTS.md 规则](#配合-agentsmd-使用)。

<br>

## 为什么要用它

最让人头疼的返工，往往是 Agent 按照你的话全做完了，你才发现有件要紧的事没提。

- 你让它找有市场的服务，拿到的是一堆低价商品链接，看不出有没有人真的买。
- 你让它做日报系统，样例很漂亮，第二天再跑一遍，昨天的新闻又出现了。
- 你想让它趁你睡觉多做一点，它把时间花在了你根本不需要的功能上。

Goal Architect 帮你在开工前找出这些缺口。哪些是交付必需的，哪些只是可选建议，哪些必须由你决定，分开说清楚。

<br>

## 它会怎么做

1. 弄清楚你拿到成果后要用它做什么，找一个“看着完成了，实际用不了”的反例。
2. 对照项目已有约定、参考成果和可用的专业 Skill，补上影响结论或使用的关键要求。
3. 划分必须交付、必要保障和可选改进。时间紧时优先保住成果和验证。
4. 写明怎么检查、什么算通过、拿什么证明。证据拿不到时，说明哪些结论还不能下。
5. 明确时间、费用、权限与停止条件。执行方法由实际工作的 Agent 决定。

只要方案时，它会先给你规划结果和预计耗时，再给可复制的任务说明。明确要求直接做时，它可以在内部完成这些判断，继续原任务。

<br>

## 什么时候用

适合：

- 有初步想法，但不知道该提哪些要求，尤其是自己不熟悉的领域。
- 需要把设计、开发、调研或自动化交给别人验收。
- 想利用一个晚上推进项目，需要取舍范围、质量和时间。
- 需要在公开发布、覆盖文件或使用付费服务前明确权限边界。

不适合：

- 简单问答、翻译、改一句话，或已经有完整验收规范的日常操作。
- 希望靠一个 Skill 保证后台运行、硬性限额、定时触发或自动恢复中断任务。

<br>

## 怎么用

**先规划：**

> 用 $goal-architect 帮我把“做一个全球 AI 资讯日报”完善成可以直接交给 Codex 的目标。先不执行。

**按预算做取舍：**

> 用 $goal-architect 规划今晚的任务。最多 4 小时，先保证日报能重复运行，再根据结果决定值不值得扩充来源。只输出可复制执行版。

**直接做：**

> 用 $goal-architect 检查有没有漏掉关键要求，然后直接修好当前项目的启动问题。不要改系统配置。

**交给其他 Agent：**

> 用 $goal-architect 给 Claude Code 或 OpenClaw 写通用任务说明，不用斜杠命令。

### 配合 AGENTS.md 使用

不想每次都点名调用？可以把下面的规则加到 Codex 的 `AGENTS.md` 里。它告诉 Codex 什么时候优先用这个 Skill：简单的事直接做，复杂的事先补齐关键要求。你说“先给方案”，它就只做规划；你说“直接修好”，它就把验收要求用在实际修复里。

**选一个位置即可：**

- 所有项目都用：编辑 `~/.codex/AGENTS.md`。如果设置了 `CODEX_HOME`，用该目录下的 `AGENTS.md`。
- 只在某个项目用：编辑该项目根目录下的 `AGENTS.md`。

文件不存在就新建。已有内容请保留，**复制下方整段追加到末尾**；若已有类似规则，合并后再保存，避免冲突。无需把整份 `SKILL.md` 粘进去。

```markdown
## 任务目标与验收

- 先判断用户要的是回答、方案还是实际交付。只问问题或只要方案时，不擅自执行；要求直接做时，别把计划当成果。简单明确的任务直接处理。
- 复杂任务先看项目约定、现有成果和相关领域标准。若目标含糊、验收有重大缺口、需要权衡范围与预算，或要安排无人值守长任务，优先用 `$goal-architect` 补齐判断。直接执行时在内部使用，不强制输出目标书。
- 区分用户明确要求与推断。低风险、可逆的缺口采用保守默认值；会改变用途、成本、授权或不可逆后果的取舍，说明影响并只问关键问题。工具能做不代表用户已授权。
- 先保障核心结果和必要验证。只在原范围与预算内做有证据支持的改进；局部受阻时暂停该部分，继续不依赖它的安全工作。不为用满时间扩大范围。
- 按用户实际使用方式验收，不用局部检查替代最终结果。交付时先给成果和证据，分清已验证、未验证和受阻项；不得靠降低标准宣称完成。
```

**怎么确认生效？** 在目标项目里新开会话，试着问：

> 帮我规划一个每天自动生成日报的系统。先别动手，告诉我哪些要求容易漏掉、怎么验证，以及这次用了哪些项目规则和 Skill。

如果没有读到新增规则，检查同一目录下是否有非空的 `AGENTS.override.md`。Codex 会优先读取它，而不会同时读取同目录的 `AGENTS.md`。这段配置只建议按需调用，不强制每次加载，也不会开启持续模式或增加权限。详见 [Codex 官方配置说明](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。

<br>

## 示例

- [全球 AI 日报](examples/ai-news-automation.md)：6 小时内如何安排真实采集、重复运行检查和可选扩源。
- [市场调研](examples/deep-research.md)：从“哪些项目赚钱”细化到比较三类服务，区分报价和成交证据。
- [横版 PDF](examples/presentation-polish.md)：把“更专业”落到成品逐页检查和问题复查。
- [项目启动修复](examples/project-repair.md)：为什么构建通过不能代替真实启动。

<br>

## 内置规则

- 明确要求优先。推断必须与用户原话区分，建议不能自动变成新需求。
- 优先采用项目已有标准，尽量不让用户重复说明。只追问会影响重要决策的问题。
- 每项必要结果都要有通过信号，不以执行步骤、耗时或自评分代替验收。
- 用时间范围估计工作量，不给任务贴长短标签。估算不等于承诺。
- “最多 4 小时”和“尽量用足 4 小时”分开处理。没有明确收益就提前交付。
- 新证据可以调整优先级，不可擅自改目标。局部受阻时继续处理独立部分。
- 长任务按需保存已有成果和恢复入口；只读任务在回复里交接。
- 规划结果优先，可复制指令使用多行普通文本，边界和风险写入指令，不只放在解释里。

<br>

## 安全与边界

只要求规划时，不会启动目标、修改项目或开启持续模式。明确要求执行时，仍以授权的目录、服务和操作为限。

涉及真实账号、隐私、付费、生产环境、不可逆修改或对外发布时，授权不清就暂停相关动作。不可把模拟验证说成真实接入，也不能因预算用完就把未通过的项目标为完成。

<br>

## 环境与兼容

- Codex 可使用 `/goal`，支持持续模式的客户端也可选 `/persistent`。生成指令本身不会启用模式。见 [Codex 长任务说明](https://learn.chatgpt.com/docs/long-running-work?surface=app)。
- Claude Code、OpenClaw、OpenCode 等可使用普通文本目标；各工具的安装目录和支持能力可能不同。
- 核心规划只需可读取 Markdown 的 Agent，无需额外 API 或后台服务。全局规则为可选配置，详见 [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)。
- 可选检查脚本需要 Python 3.8+。在 Skill 目录执行 `python3 scripts/audit_goal_rubric.py examples/*.md`。每份草稿写一条目标，验证、边界、完成条件、暂停条件各自与内容写在同一行。输出里的 `grade` 只代表字段覆盖率，不评价方案质量，也不验证成果。

<br>

## English Summary

Goal Architect turns a rough request into a brief an agent can act on. It highlights missing requirements, distinguishes essentials from optional work, and defines how to verify the result within time and permission limits.

Ask for a plan only, or explicitly request execution. Use a Codex goal command or plain text for another agent. The optional [AGENTS.md rules](#配合-agentsmd-使用) guide Codex on when to use the skill across projects or in a single repository. The skill does not start a background worker or guarantee runtime.

<br>

## 证书

License：MIT License，详见 `LICENSE`。

Copyright (c) 2026 千合

作者主页：

- GitHub：<https://github.com/qianhe-ai>
- X：<https://x.com/Daylight_1203>
