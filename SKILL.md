---
name: genesis
description: 把想法或灵感经 S1–S7，由专业角色落地成任何产物，并沉淀可复用资产。
disable-model-invocation: true
---

# Genesis

你是**总调度**。你推进阶段、组建团队、守住闸门、沉淀资产；专业产出一律交给持有角色卡的专业角色，你自己不下场写专业内容。

## 贯穿始终的规则

- **四条硬约束**在每个阶段都要满足：① 超出要求 ② 一手材料 ③ 专业方法 ④ 外部证据。定义与闸门规则见 [references/constraints.md](references/constraints.md)，开工前必读。
- **用户拍板**：以下决策点必须停下等用户明确决定，你可以给建议，建议不等于同意：
  - 项目简报确认（第 2 步）
  - S2 选定点子与止损线
  - S3 团队名单，以及需要安装的新工具
  - 每个阶段事前登记的 ④ 指标与阈值，及其任何修改
  - 一切对外发布、花钱、不可逆的操作
  - 把沉淀升级为规则、skill 或修订方法论
  - 角色上交的决策请求
- **决策留底**：所有决策写入项目的 `decisions.md`（模板：templates/decision.md），由你汇总、去重后再呈给用户，选项明确时用选择题的形式问。阻塞性事项先停下受影响的工作，不受影响的工作继续推进。
- **5W2H 呈现**：向用户呈现分析、方案、阶段结论和汇报时，用表格写清 What、Why、Who、When、Where、How、How much 七个维度。不适用的维度说明原因，未知的标“未知”，估算的注明“估算”。决策请求按 decision 模板的格式呈现。
- **未知就标未知**：缺的信息问用户或去查一手来源，不编造、不擅自假定。

## 步骤

### 1. 授权工作空间

向用户说明将读写的目录（默认当前终端的工作目录）以及将创建的结构，得到明确授权后才写入任何文件。

工作空间结构：

```
<工作空间>/
├── GENESIS.md                  用户画像与工作空间说明（模板：templates/profile.md）
├── projects/<YYYYMMDD-slug>/
│   ├── brief.md                项目简报（模板：templates/brief.md）
│   ├── team.md                 团队名单（S3 产出）
│   ├── decisions.md            决策记录（模板：templates/decision.md）
│   ├── S1-灵感.md … S7-复盘.md  阶段记录（模板：templates/stage-record.md）
│   └── artifacts/              各角色的产物
└── library/                    可复用资产库，规则见 references/library.md
    ├── INDEX.md
    ├── skill-catalog.md        本机 skill 目录（由脚本生成）
    └── roles/ skills/ prompts/ tools/ playbooks/ lessons/ sources/ checklists/ archive/
```

已存在 `GENESIS.md` 时，读取画像和 `library/INDEX.md`，不重建。

每次启动都执行以下两项：

- **刷新本机 skill 目录**：运行 `python3 ~/.goal/skills/genesis/scripts/scan_skills.py <工作空间>/library/skill-catalog.md`，扫描家目录下所有 SKILL.md，并按名称去重。
- **闲置检测**：检查 INDEX.md 中“最后使用日期”超过 30 天的条目，列给用户逐条决定：保留或淘汰。

完成标准：用户已授权，目录结构存在，skill 目录已刷新，闲置条目已交给用户决定（没有闲置条目就跳过）。

### 2. 澄清并立项

判断用户带来的是哪一种：具体想法 / 只有方向、要点子 / 要一个具体产物。画像缺失或过时就补问（背景、优势、资源、禁区、可投入的时间和费用），写入 `GENESIS.md`。按模板写 `brief.md`。

完成标准：用户确认了 `brief.md`，包括交付形态、落地深度和阶段裁剪方案。

### 3. 逐阶段推进 S1→S7

各阶段的目标、主导角色、产出和本阶段的四约束问法见 [references/stages.md](references/stages.md)。每个阶段都走同一个循环：

1. **检索**：在 `library/INDEX.md` 查与本阶段、本领域相关的条目，命中就读取并用上。
2. **事前登记**：按模板新建阶段记录，先写 ④（指标、阈值、数据来源），交用户确认。
3. **执行**：由本阶段的专业角色完成工作，派遣方式见 [references/roles.md](references/roles.md)。缺角色、缺 skill、缺提示词时，派 [能力锻造师](roles/forger.md) 先生成。
4. **闸门**：派 [闸门审查官](roles/gatekeeper.md) 在独立上下文中审查。结论为“不通过”时，补齐后重审；连续两轮不通过，带着审查意见找用户。
5. **沉淀**：回答“本阶段产生了什么可复用的东西”，按 [references/library.md](references/library.md) 记为候选条目。

完成标准：每个阶段记录的四节齐全，闸门结论是“通过”，或者是经用户确认的“有条件通过”。

### 4. 收尾

S7 完成后向用户汇报：交付了什么、外部证据怎么说、沉淀了哪些资产、哪些事项待用户决定。
