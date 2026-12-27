# 部署清单（模块 ↔ 项目接口）

> 本文件只回答四件事：哪个模块拥有它、谁投什么、投到哪、哪份算原文。
> 规则正文不在本文件；模块边界见 `modules.md`。

## 一、七条权威规则

1. **快照型**（dual-use）：skill 是源，项目是只读快照；升级时重拷或 diff，**项目不改这份快照**。
2. **工作副本型**（deploy-only）：项目是工作副本，可编辑；skill 模板是上游默认。升级**不覆盖**项目副本，只提供 diff。
3. **skill-only**：skill 是唯一副本，项目没有。
4. **脚本**：skill 是源，项目是复制品；项目不改脚本，要变体回 skill 侧。
5. **dual-use 路径**：dual-use 文件用**裸文件名**（`lifecycle.md` / `verification.md` / `acceptance.md` / `methodology.md` / `teach-back-verifier-prompt.md`），两边同名；脚本用 `scripts/`。**不写 `references/`，也不写 `docs-templates/`**。
6. **投放闭包**：投放件里的引用，必须落到投放后的项目里真实存在的东西；**skill-only 内容不构成依赖**。
7. **反向闭包**：投放件里不留投放过程。只对"正在投放的人"有意义的句子（怎么复制、投到哪、填完删什么）留在本文件与 `setup.md`；进了产物就是污染。判据：`scripts/delivery-residue.txt`。
8. **变体登记**：项目改脚本 / 加规则例外，必须在项目 L1 登记（理由 / 状态：待回写 / 批准）；未登记的分叉按漂移处理，升级时按登记重放。

## 二、skill-only（不投）

| 文件 | 模块 | 用途 |
| --- | --- | --- |
| `SKILL.md` | M0 | 入口：理念、契约、引用/索引、主线、路由 |
| `references/modules.md` | — | 模块边界与状态表（地图本身） |
| `references/setup.md` | M1 | 建立：起点 / 骨架 / 投放动作 / 首轮收尾 |
| `references/authoring.md` | M2 | 写入：三段式 / 层与深度 / 问题库 |
| `references/tooling.md` | M6 | 工具：脚本 + 接线 |
| `references/calibration-guide.md` | M5 | 复核校准；只在 skill 侧 |
| `references/glossary.md` | M0 | skill 自有术语 |
| `tests/`、`eval/` | — | skill 维护与自测 |

## 三、快照型（skill 源 + 项目只读）

这 5 份属于 M0 / M3 / M4 / M5。**methodology 与 lifecycle 立即投；其余触发时必投**——投放件已经点名它们，不投就是死链。

| 文件 | 模块 | 投到 | 触发 |
| --- | --- | --- | --- |
| `templates/methodology.md` | M0 | `docs-templates/methodology.md` | **立即** |
| `references/lifecycle.md` | M3 | `docs-templates/lifecycle.md` | **立即**（DoD 自检）/ 演进 / 核对 |
| `references/verification.md` | M5 | `docs-templates/verification.md` | 核对 / 版本审计 |
| `references/acceptance.md` | M4 | `docs-templates/acceptance.md` | 复跑既有流程 / 出现 N2 / 非功能 / 视觉需求 |
| `references/teach-back-verifier-prompt.md` | M5 | `docs-templates/teach-back-verifier-prompt.md` | 派复核 |
| `references/deployment.md`（本文件） | — | 不投 | — |

## 四、工作副本型（项目可编辑）

| 文件 | 模块 | 投到 | 触发 | 备注 |
| --- | --- | --- | --- | --- |
| `templates/l1-memory.md` | M2 | 项目根 `AGENTS.md` / `CLAUDE.md` / … | **立即** | 文件名按本节「L1 文件名」 |
| `templates/architecture.md` | M2 | `docs-templates/architecture.md` → `docs/architecture.md` | 按需 | L2 |
| `templates/module-doc.md` | M2 | `docs-templates/module-doc.md` → `docs/modules/<name>.md` | 按需 | L3；文首状态行必填 |
| `templates/glossary.md` | M2 | `docs-templates/glossary.md` → `docs/glossary.md` | 按需 | 跨模块术语 |
| `templates/core-analysis.md` | M2 | `docs-templates/core-analysis.md` → `docs/core-analysis.md` | 按需（先问作者） | L4，可选 |
| `templates/decisions-readme.md` | M3 | `docs/decisions/README.md` | 按需 | 决策读法 |
| `templates/adr-template.md` | M3 | `docs/decisions/adr-XXX-<短描述>.md` | 按需 | 单条 ADR;编号取目录下一个递增 |

**L1 文件名（按宿主）：**

| 宿主 | 文件名 |
| --- | --- |
| OpenCode / Codex / 通用 | `AGENTS.md` |
| Claude Code | `CLAUDE.md` |
| Cursor | `.cursor/rules/project.mdc` |
| Windsurf | `.windsurfrules` |
| GitHub Copilot | `.github/copilot-instructions.md` |

**投放动作（工作副本型一律）：** 拷贝后删掉目标文件里的 `<!-- … -->` 引导注释——它们只对填写者可见，不进产物。

**同步基线不进正文：** 投放件的来源版本记在投放目录的 `.sync-base`（一行一个 `文件名 来源@sha  # 类型`），升级时据此算 diff；正文里不写 `synced-from`。

## 五、脚本

| 文件 | 模块 | 投? | 备注 |
| --- | --- | --- | --- |
| `check-doc-refs.sh` / `.ps1` | M6 | **立即** | 核心结构核对 |
| `review-backlog.sh` / `.ps1` | M6 | **立即** | 复核 delta，不判定 |
| `run-n2-acceptance.py` | M6 | **立即** | N2 验收执行 |
| `_doc_common.py` | M6 | **立即** | Python 检查器共享库 |
| `l2-docs.txt` | M6 | **立即** | L2 文件名清单 |
| `check-code-refs.py` | M6 | 按需 | 项目大量用反引号路径时 |
| `check-consistency.py` | M6 | 按需 | 只要高价值警告时 |
| `delivery-residue.txt` | M6 | **立即** | 投放残留词表（反向闭包判据）；与 `check-consistency.py` 同拷 |
| `check-docs-sync` / `lint-doc-structure` | M6 | 不投 | 已决移除 |

## 六、项目自建

L1、`docs/`（architecture / modules / glossary / core-analysis / n2-acceptance.json）、`docs/decisions/`、`docs/reviews/`、`docs/archive/`、`docs/experiment/`、`task_plan.md`、`.live`、`.ignore`。
这些由项目自己维护，skill 只在建立时创建骨架，之后不覆盖。

## 七、已删 / 待定

> 下表是**历史名**：原都在 `references/` 下，现已删除或并入；只写文件名，避免被行内路径检查当成活引用。

| 文件 | 原类 | 处置 |
| --- | --- | --- |
| layout.md | skill-only | 由本文件替代 |
| conversation-map.md | skill-only | 已并入 `authoring.md` §五 |
| skill-glossary.md | skill-only | 已恢复为精简版 `glossary.md` |
| temporal-model.md | 快照型 | 已并入 `lifecycle.md` |
| evolution-rules.md | 快照型 | 已并入 `lifecycle.md` |
| review-panel.md | 快照型 | 已并入 `verification.md` |
| verifying-n2.md | 快照型 | 已并入 `acceptance.md` |
| verifying-nonfunctional.md | 快照型 | 已并入 `acceptance.md` |
| wiring.md | skill-only | 已并入 `tooling.md` |
| search-surface.md | skill-only | 机制已内联进 `decisions-readme`；检索面规则已并入 `lifecycle.md` §九（D2 已解决） |
| adr-example.md | 快照型 | 已用 `decisions-readme.md` 的迷你示例替代，不恢复独立文件 |

**升级旧项目：** 投 `lifecycle.md` + `verification.md` + `acceptance.md`；把旧的 `docs-templates/temporal-model.md` / `evolution-rules.md` / `review-panel.md` / `verifying-n2.md` / `verifying-nonfunctional.md` 标 `expired` 或删除（内容已并入 lifecycle / verification / acceptance），并改项目 methodology 里的引用。

**升级到反向闭包（存量项目）：** 本版起投放件不留投放过程（§一 第 7 条），`check-consistency.py` 会按 `delivery-residue.txt` 报 `[delivery-residue]`。老项目按三步走：

1. **先看清单**：`python scripts/check-consistency.py --root .`（不加 `--strict`，只看不拦），拿到 `[delivery-residue]` 列出的 `文件:行` 与原文。`docs-templates/` 也在扫描范围内——模板副本就在那里。
2. **逐行处理，不整段删**：模板身份句（「本文件是…模板」「复制本文件到…」「使用方式：…」）整行删；写作规则句（「只写现状」「目录归 L1 的活文档索引」）**改写保留**——它们对读者仍有用，删了会写错。
3. **快照型直接重拷**：`methodology.md` / `lifecycle.md` / `verification.md` / `acceptance.md` 是只读副本，用新版覆盖，不手工改。

清理完再开 `--strict`。检查默认不阻断，未清理的项目照常能跑。

**methodology 的边界**：它是 skill 规则的**投放副本**，不是独立的规则书——项目不改它，skill 升级时重拷。项目特有的约定写在 L1 / `docs/` 里（如条款前缀、跨层工件族），不写进 methodology。
