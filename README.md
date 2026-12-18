<p align="center">
  <a href="assets/media/genesis.mp4">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="assets/media/cover.png">
      <img src="assets/media/genesis.webp" width="100%" alt="Genesis · 从一个想法，到真实成果。光点组成专业团队，经过独立审查，汇聚成交付物。">
    </picture>
  </a>
</p>

<p align="center">
  <a href="assets/media/genesis.mp4"><strong>▶ 观看 30 秒宣传片</strong></a> ·
  <a href="#真实案例">看亚丁短片</a> ·
  <a href="#多智能体架构">架构图</a> ·
  <a href="#支持的-agent">Agent 兼容性</a> ·
  <a href="#安装">安装</a> ·
  <a href="#快速开始">快速开始</a>
</p>

# Genesis

Genesis 是一个让多个智能体协作完成项目的 **Agent Skill**。你可以带来一个想法、一个还没想清楚的方向，或一件具体要交付的东西。总调度按任务组织专业角色，独立审查官核查证据，关键决定由你做。

适合需要调研、跨专业协作或反复验证的项目。只想改一行代码或问个小问题，直接问 Agent 更快。

## 真实案例

### 亚丁 · 两张照片，一条竖屏短片

> 背影不会告诉你，那个人孤不孤独。

从雪峰拉远，草甸上出现两个人的背影。山体的位置几乎没动，镜头里却换成了一个人。这次转场用到了两张实拍照片。制作脚本先对齐山体，再用 2.8 秒叠化完成切换。

<p align="center">
  <a href="assets/media/yading.mp4"><img src="assets/media/yading-01.jpg" width="30%" alt="短片第 4 秒，云雾中的亚丁雪峰"></a>
  <a href="assets/media/yading.mp4"><img src="assets/media/yading-02.jpg" width="30%" alt="第 16 秒，两个人从草甸走过"></a>
  <a href="assets/media/yading.mp4"><img src="assets/media/yading-03.jpg" width="30%" alt="第 29 秒，一个人走过同一片草甸"></a>
</p>
<p align="center"><a href="assets/media/yading.mp4"><strong>▶ 观看《亚丁》配乐版 · 46.8 秒</strong></a></p>

| 环节 | 这个项目里发生了什么 |
|---|---|
| 选题 | 从自驾经历和摄影素材出发，整理选题、检索一手证据。拍摄者选定两张照片和文案。 |
| 制作 | 用 Swift 编排取景、镜头运动、字幕和转场，输出封面、无声版与配乐版。 |
| 实测 | 两版原片均为 2160 × 3840、30 帧/秒，各 1,404 帧。上方提供 1080 × 1920 的配乐版，保留完整时长和原音轨。 |
| 复盘 | 短片是中途增加的交付物。事前没定画质标准，问题由用户发现。Genesis 随后补入了[新增产物先定标准、审查后再报告完成](references/constraints.md#关键结论的验证)的规则。 |

此案例展示从选题中衍生出的作品，未记录完整的七阶段验收。影像与配乐仅供观看，未包含在项目的 MIT 许可中。

## 多智能体架构

Genesis 采用**层级式多智能体协作架构**。你向总调度提出目标，它把任务分派给专业子智能体，并另请未参与制作的审查官检查原始材料和产物。每个阶段都需要审查。

![Genesis 完整架构。用户向总调度授权，总调度管理项目记录、角色生成、专业执行与独立审查。各阶段检索资产库并记录候选经验。](assets/diagrams/architecture.svg)

| 角色 | 职责 | 工作依据 |
|---|---|---|
| 用户 | 确认目标、投入上限、验收标准和关键决策 | [项目简报](templates/brief.md)、[决策记录](templates/decision.md) |
| [总调度](SKILL.md) | 拆分任务、派遣角色、汇总决策、推进阶段 | 项目记录和资产索引 |
| [能力锻造师](roles/forger.md) | 补充缺少的角色卡、技能或提示词，先设计用例，再试运行 | 一手职业资料、外部基准 |
| [专业子智能体](references/roles.md) | 按各自的角色卡执行任务，对关键产物交叉评审 | [角色卡](templates/role-card.md)、本阶段验收标准 |
| [闸门审查官](roles/gatekeeper.md) | 在独立上下文中检查原始证据、产物和授权记录，给出是否放行的结论 | [审查规则](references/constraints.md)、[阶段记录](templates/stage-record.md) |

### 按任务组队

内置角色只有能力锻造师与闸门审查官。研究、制作、测试等角色按项目需要生成。总调度优先复用合适的现有能力，缺失时再补齐。角色卡定义分工，实际派遣由运行 Genesis 的 Agent 工具负责。

![按需组队。总调度先查已有角色、资产、技能和工具，缺少能力时生成并试运行，用户确认名单后再分工。](assets/diagrams/multi-agent.svg)

**设计图导航** · [七阶段](#工作流程) · [四条约束](#四条硬约束) · [独立审查](#独立审查) · [用户授权](#哪些事由你决定) · [复用经验](#复用经验)

## 安装

### 支持的 Agent

Genesis 使用通用的 `SKILL.md` 组织指令，配套模板和一个仅依赖 Python 标准库的脚本，无需后台服务。能读取这种技能的工具都可以尝试加载。完整运行还要看三项能力。

1. **本地执行**。能读写获准的工作空间、访问技能目录并运行 Python 3。
2. **独立审查**。能派遣使用全新上下文的子智能体，把原始材料交给它核查。同一对话里切换角色不能满足这一要求。
3. **用户确认**。可以暂停受影响的任务，等你确认指标、费用、发布等事项后再继续。

下表区分 Genesis 的实际使用记录与平台文档。**文档支持**表示官方资料列出了对应能力，Genesis 在该工具上的完整流程尚未实测。下表适用于本地 Agent 客户端，同名模型的普通网页聊天不一定具备这些能力。

#### 国内工具

| 工具及技能文档 | 技能目录或入口 | 适配情况 |
|---|---|---|
| [Qwen Code](https://qwenlm.github.io/qwen-code-docs/en/users/features/skills/) | `~/.agents/skills/`，输入 `/genesis` | 文档支持。用[具名子智能体](https://qwenlm.github.io/qwen-code-docs/en/users/features/sub-agents/)独立审查，避免继承主对话历史。 |
| [腾讯 CodeBuddy Code](https://www.codebuddy.cn/docs/cli/skills) | `~/.codebuddy/skills/`，输入 `/genesis` | 文档支持。可配置[独立子代理](https://www.codebuddy.cn/docs/cli/sub-agents)。 |
| [TRAE 国内版 IDE](https://docs.trae.cn/ide_skills?lang=zh) | `~/.trae-cn/skills/`，输入 `/genesis` | 文档支持。检查 [Subagents](https://docs.trae.cn/ide_subagents) 是否启用。 |
| [Kimi Code CLI](https://moonshotai.github.io/kimi-cli/zh/customization/skills.html) | `~/.agents/skills/`，输入 `/skill:genesis` | 文档支持。审查用[新实例](https://moonshotai.github.io/kimi-cli/zh/customization/agents.html)。仅手动调用的限制待确认。 |
| [DeepSeek Harness](https://deepseek-harness.github.io/deepseek-harness/reference/subsystems/skills) | 项目下 `.agents/skills/genesis/SKILL.md` | 文档支持。独立审查选 [spawn](https://deepseek-harness.github.io/deepseek-harness/reference/subsystems/subagent)，避免继承父会话。 |
| [Qoder CN IDE](https://docs.qoder.cn/user-guide/skills) | `~/.qoder-cn/skills/`，输入 `/genesis` | 文档支持。按需配置[自定义智能体](https://docs.qoder.cn/user-guide/custom-agent)。 |

#### 国外工具

| 工具及技能文档 | 技能目录或入口 | 适配情况 |
|---|---|---|
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/`，输入 `/genesis` | 已在实际项目使用，见[亚丁短片](#真实案例)。 |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/`，输入 `$genesis` | 项目记录显示 codex-cli 0.177.1 已识别，完整流程未测试。 |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/`，明确要求使用 genesis 技能 | 文档支持。按提示确认启用，并向[子智能体](https://geminicli.com/docs/core/subagents/)授予所需的读取权限。 |

运行技能需要 Python 3，按下列方式下载还需要 Git。以下命令适用于 macOS 和 Linux 终端，项目在 macOS 和 Python 3.9.6 上有运行记录。

### 第 1 步：下载

已有完整源码的用户可以将技能目录放在 `~/.goal/skills/genesis`，直接从第 2 步开始。以下克隆命令和页尾的 Star History 图表需要 GitHub 仓库公开可访问。

```bash
mkdir -p ~/.goal/skills
git clone https://github.com/SourceSeeker-SameOrigin/genesis.git ~/.goal/skills/genesis
```

请保留这个位置。当前扫描脚本和内置角色的调用指令会查找 `~/.goal/skills/genesis`。

### 第 2 步：让工具找到 Genesis

支持软链接的工具可以共用一份源码。示例使用 Codex、Qwen Code 等工具的用户级目录。Claude Code 用户将第一行改为 `skills_dir="$HOME/.claude/skills"`。DeepSeek Harness 用户在项目根目录执行时，可用 `skills_dir="$PWD/.agents/skills"`。该变量应指向存放各个技能的父目录。其他客户端请按上表选择目录，或在工具中导入整个技能目录。

```bash
skills_dir="$HOME/.agents/skills"
target="$skills_dir/genesis"
if [ -e "$target" ] || [ -L "$target" ]; then
  echo "入口已存在，请检查 $target"
elif [ -f "$HOME/.goal/skills/genesis/SKILL.md" ]; then
  mkdir -p "$skills_dir" && ln -s "$HOME/.goal/skills/genesis" "$target"
else
  echo "未找到 Genesis，请先检查下载位置。"
fi
```

### 第 3 步：检查

新开一个会话，在工具的技能列表中查找 `genesis`。Claude Code 可查看 `/genesis` 补全，Codex 可输入 `$` 搜索，Gemini CLI 可用 `/skills list`。识别成功后，先在专用目录试做一个只到选题阶段的小项目，核对审查记录和用户决策是否齐全。

<details>
<summary>跨工具使用、更新和卸载</summary>

- **调用方式**。Genesis 为 Claude Code 和 Codex 配置了手动调用。其他工具是否会自动加载，取决于各自的技能策略。
- **消息传递**。规则中的 `SendMessage` 是 Claude Code 的工具。其他工具使用相应的消息接口，或带上已确认的决策编号重新派遣角色。
- **独立审查**。若无子智能体功能，可另开全新会话，提供审查角色卡、规则、阶段记录、决策与产物原文，请它只读核查。此时需要人工移交，无法自动完成多智能体调度。
- **更新**。通过 Git 克隆且工作区干净时，可用 `git -C ~/.goal/skills/genesis pull --ff-only` 更新。
- **卸载**。用 `ls -ld` 核实目标确实是指向 Genesis 的软链接，按需仅移除该入口。多个工具可能共用 `~/.agents/skills/genesis`，移除会同时影响它们。工作空间和源码可以保留。

</details>

## 快速开始

### 1. 进入一个专门的目录，启动 agent

```bash
mkdir -p ~/Documents/genesis
cd ~/Documents/genesis
claude      # 或 codex、gemini
```

> **不要直接用家目录作为工作空间。** Genesis 会创建 `library/`，而 macOS 默认不区分大小写，`~/library` 就是系统的 `~/Library`。

### 2. 说出你的想法

以 Claude Code 为例。Codex 把 `/genesis` 换成 `$genesis`，Gemini CLI 换成“使用 genesis skill，”。

| 你的情况 | 可以这样输入 |
|---|---|
| 没有想法，想要点子 | `/genesis 有什么想法吗` |
| 有方向 | `/genesis 我喜欢自驾和摄影，有什么内容可以做` |
| 有具体想法 | `/genesis 我想做一个帮独居老人记录用药的小工具` |
| 想做可复用的能力 | `/genesis 把每周写周报这件事做成一个 skill` |
| 只要方案，不做成品 | `/genesis 帮我筛选副业点子，只做到 S2` |
| 继续之前的项目 | `/genesis 继续 <项目名>` |

### 3. 回答问题，确认关键决定

下面是一段示意对话，实际问题会随项目变化：

```text
你      ：/genesis 我喜欢自驾和摄影，有什么内容可以做
Genesis ：工作空间建在哪里？每周能投入多少时间？费用上限是多少？
你      ：当前目录；5 小时以内；0 元
Genesis ：这是项目简报（图文样品，不对外发布），确认吗？
你      ：确认
Genesis ：证据标准：3 个以上独立来源才算“已证实”，可以吗？
你      ：可以
Genesis ：（生成角色 → 发散选题 → 逐个查证 → 独立审查）
          这是候选清单和证据等级，请选 1–2 个。
```

### 4. 查看结果

- `projects/<项目>/brief.md`：确认过的简报
- `projects/<项目>/decisions.md`：你做过的每个决定
- `projects/<项目>/S1-灵感.md` 等：各阶段的依据和审查结论
- `projects/<项目>/artifacts/`：成品和中间产物

## 工作流程

![从灵感、筛选、组队和执行，到验证、交付与复盘。可复用的经验进入资产库。](assets/diagrams/lifecycle.svg)

| 阶段 | 目标 | 主要产出 | 需要你决定 |
|---|---|---|---|
| S1 灵感 | 先放开发散，再逐个配证据 | 带证据等级的候选清单 | 证据指标 |
| S2 筛选 | 砍到 1–2 个，定止损线 | 打分表、事前验尸、推荐方案 | 选定点子和止损线 |
| S3 组队 | 拆分工作，备齐角色和工具 | `team.md`、角色卡 | 团队名单、新工具 |
| S4 执行 | 完成产物并交叉评审 | `artifacts/` 下的产物 | 超出简报范围的事 |
| S5 验证 | 用外部证据检验 | 与事前阈值的逐项对比 | 需要真人参与的环节 |
| S6 交付 | 交到使用者手里 | 交付物、检查清单、回滚方案 | 发布、花钱、不可逆操作 |
| S7 复盘 | 校准判断，沉淀资产 | 预测与实际对比、改进提议 | 升级 skill 或修改方法论 |

每个阶段都走同一个循环：

```text
检索资产库 → 事前登记指标 → 专业角色执行 → 独立闸门审查 → 沉淀可复用资产
```

阶段可以按项目裁剪或合并，但要写明理由并经你确认。完整规范见 [references/stages.md](references/stages.md)。

## 四条硬约束

![每个阶段核对四件事，即授权范围内可多做的工作、一手材料、专业方法和外部证据。](assets/diagrams/constraints.svg)

| # | 约束 | 每次要回答的问题 |
|---|---|---|
| ① | 超出要求 | 这一领域的高手会做、但用户没要求的事是什么？ |
| ② | 一手材料 | 高手会从哪份最原始的材料起步？ |
| ③ | 专业方法 | 高手具体会用什么方法和工具？ |
| ④ | 外部证据 | 除了用户和 AI，还有什么能证明结果是对的？ |

## 独立审查

![事前登记、执行实测、核查结论、独立审查。通过后继续，有条件通过需用户确认，不通过则返工。](assets/diagrams/verification.svg)

审查通过后可推进下一阶段。若有条件通过，审查官列出未验证项和风险，等你确认。若未通过，执行者补齐问题再送审，连续两轮未通过就交给你决定。S1 只检查每个点子是否查过证据、分级是否如实，证据不足的点子仍可保留。

一旦出错就会改变你的决定、闸门结论或产物能否使用的结论，属于**关键结论**，另外要做到：

- 能用计算或测试验证的，查找公开的方法、算法或脚本，实际运行并留下记录。
- 标明“已复现”“仅有来源”或“未验证”。
- 中途新增的产物也要先定验收标准，审查前只能说“已做出，待审查”。

完整规则见 [references/constraints.md](references/constraints.md)。

## 哪些事由你决定

![总调度上交立项、验收、对外操作和资产升级等决策。等待期间只暂停依赖该决定的工作。](assets/diagrams/human-in-the-loop.svg)

Genesis 可以给建议，但以下事项必须等你明确同意：

- 项目简报，以及每个阶段的证据指标和阈值
- 选定的点子和止损线
- 团队名单，以及要安装的新工具
- 对外发布、花钱和不可逆的操作
- 新增或升级 skill、规则，以及修改方法论

所有决定都记入项目的 `decisions.md`。

## 工作空间

工作空间与 skill 本身分开，位置由你授权：

```text
<工作空间>/
├── GENESIS.md                    用户画像与工作空间说明
├── projects/<YYYYMMDD-slug>/
│   ├── brief.md                  项目简报
│   ├── team.md                   团队名单
│   ├── decisions.md              决策记录
│   ├── S1-灵感.md … S7-复盘.md   阶段记录
│   └── artifacts/                各角色的产物
└── library/
    ├── INDEX.md                  资产索引
    ├── skill-catalog.md          本机 skill 目录
    └── roles/ skills/ prompts/ tools/ playbooks/ lessons/ sources/ checklists/ archive/
```

## 复用经验

![候选资产要在另一个项目或场景再次成功使用，累计至少两次且有外部证据，才能进入已验证状态。](assets/diagrams/evolution.svg)

例如，一份在短片项目中整理的画质检查清单，先记录为候选。另一个项目使用它发现了字幕遮挡，且留下了对照结果，才有依据把它标为已验证。升级成技能或规则还需你批准。

资产有四种状态：**候选 → 已验证 → 固化**，不再适用的转为**淘汰**。超过 30 天没用的资产会列给你，由你决定去留。规则见 [references/library.md](references/library.md)。

## 仓库结构

```text
genesis/
├── SKILL.md                 主指令：总调度的规则和步骤
├── README.md                本文件
├── REVISIONS.md             方法论修订记录
├── LICENSE                  MIT 许可证
├── references/
│   ├── constraints.md       四条硬约束、闸门规则和关键结论的验证
│   ├── stages.md            S1–S7 阶段规范
│   ├── roles.md             角色的查找、生成和派遣
│   └── library.md           资产库规则
├── assets/                  README 架构图、宣传动画和案例媒体
│   ├── diagrams/
│   └── media/
├── agents/
│   └── openai.yaml          Codex 配置：仅手动调用
├── roles/
│   ├── forger.md            能力锻造师
│   └── gatekeeper.md        闸门审查官
├── templates/               简报、决策、画像、阶段记录、角色卡和资产条目模板
└── scripts/
    └── scan_skills.py       扫描本机 skill
```

扫描脚本也可以单独使用。不带参数时只打印结果，不写文件：

```bash
python3 ~/.goal/skills/genesis/scripts/scan_skills.py
python3 ~/.goal/skills/genesis/scripts/scan_skills.py ./skill-catalog.md
```

## 隐私与安全

- **外部资源**：页尾的 Star History 图表由第三方服务生成。宣传片与案例视频使用仓库内的文件。
- **技能来源**：扫描到的文件可能是示例、历史版本或归档副本。执行前请核对来源、适用平台和授权范围。
- **扫描范围**：脚本会遍历家目录，跳过 `Library`、`node_modules`、`.git` 等目录，只读取名为 `SKILL.md` 的文件。脚本本身不联网。
- **会进入对话的内容**：agent 读取的文件会作为上下文发送给你所用的模型服务；联网检索时，检索词会发送给搜索服务。
- **不要公开工作空间**：`GENESIS.md` 有你的个人画像，`skill-catalog.md` 有本机路径，`projects/` 可能有未公开的素材。
- **操作权限**：实际能执行什么，由你所用 agent 的权限设置控制。Genesis 的规则不能代替权限设置。

## 已知局限

- **规则靠 AI 遵守**，没有程序强制，可能漏做。重要结果请自己核对。
- **审查官也是 AI**，独立上下文能减少偏差，但不等于真人专家评审。
- **消耗较多**：多个子代理加联网检索，耗时和用量都明显高于普通对话。
- **部分来源打不开**：需要登录或限制抓取的平台无法核实，相关结论会标为“检索受限”或“推测”。
- **安装路径写死**：目前须安装在 `~/.goal/skills/genesis`。
- **只有中文**：指令、模板和默认产出都是中文。
- **不能代替持证专业人士**：医疗诊断、法律意见、结构安全、金融投资建议、资质认证等，须由持证人员确认。

## 常见问题

**找不到 genesis？**
先确认第 2 步的链接指向 `~/.goal/skills/genesis`，再新开一个会话；Codex 还不行就重启。

**可以只要点子，不做成品吗？**
可以。在确认项目简报时说明只做到 S2。

**七个阶段都必须走吗？**
不必。小项目可以合并阶段，但四条硬约束不能删除。

**中断后怎么继续？**
回到同一个工作空间，输入 `/genesis 继续 <项目名>`。进度保存在项目文件里。

**国内外哪些 Agent 可以使用？**
参见[各工具的兼容性与验证记录](#支持的-agent)。欢迎反馈工具版本、复现步骤和缺少的能力。

## 参与改进

欢迎提交 Issue 和 Pull Request。修改方法论时，请说明：

1. 改哪个文件，怎么改。
2. 依据是什么，最好有实际项目中的例子。
3. 怎样验证改动有效。

合并后在 [REVISIONS.md](REVISIONS.md) 中记录。请不要在 Issue 中粘贴个人画像、密钥或未公开的项目资料。

## 许可证

[MIT](LICENSE) © 2026 SourceSeeker-SameOrigin。项目代码和技能文档采用 MIT 许可证，使用时请保留版权和许可声明。案例照片、短片及其配乐不在此许可范围内。

---

<h3 align="center">如果 Genesis 对你有帮助，请给个 <a href="https://github.com/SourceSeeker-SameOrigin/genesis">Star</a> 支持一下！</h3>

<p align="center">
  <a href="https://www.star-history.com/#SourceSeeker-SameOrigin/genesis&amp;Date">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=SourceSeeker-SameOrigin/genesis&amp;type=Date&amp;theme=dark">
      <img src="https://api.star-history.com/svg?repos=SourceSeeker-SameOrigin/genesis&amp;type=Date" width="88%" alt="Genesis 的 GitHub Star 历史曲线，点击查看 Star History">
    </picture>
  </a>
</p>
<p align="center"><a href="https://www.star-history.com/#SourceSeeker-SameOrigin/genesis&amp;Date">查看 Genesis 的 Star History</a></p>
