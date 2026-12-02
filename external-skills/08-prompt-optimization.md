# 08 · Prompt 优化与重写

覆盖模糊需求澄清、用户/系统 Prompt 重写、Agent 场景下的上下文补全、模型适配和迭代优化。

本类收录 **3** 项外部工具 / Skill：**1 项独立 Prompt 优化系统（提供 MCP 接口）和 2 项指令型 Agent Skill**。

> **收录性质：外部资源链接索引。** 本页只介绍、比较第三方资源，不复制其源文件，不代表已安装或已接入 Codex、Claude Code、DeepSeek Harness 等环境。Stars 为 **GitHub 仓库级**指标，不代表单个 Skill 的独立使用量或效果评分；快照日期：**2026-11-21**。以下判断基于公开 README、Skill 指令、MCP 接口源码与项目文档，**未在目标 Agent 环境中运行端到端测试**。

## 资源总览（3）

| 资源 | 类型与核心能力 | 原始地址 | Stars（仓库） | 质量与使用提示 |
| --- | --- | --- | ---: | --- |
| **Prompt Optimizer** <small>(linshenkx/prompt-optimizer)</small> | 独立优化系统；通过 MCP 提供用户 Prompt 优化、系统 Prompt 优化和指定要求下的迭代重写。 | [仓库](https://github.com/linshenkx/prompt-optimizer) · [MCP 文档](https://github.com/linshenkx/prompt-optimizer/blob/develop/docs/user/mcp-server.md) | 42,088 | 社区规模较大、持续维护；MCP 需单独的模型服务，不会自动读取 Agent 历史或拦截输入。 |
| **Prompt Master** <small>(nidhinjs/prompt-master)</small> | Agent Skill；提取任务意图、诊断 Prompt 缺陷，选择面向目标工具的优化模板，并可携带当前会话决策。 | [仓库](https://github.com/nidhinjs/prompt-master) · [SKILL.md](https://github.com/nidhinjs/prompt-master/blob/main/SKILL.md) | 16,196 | 原项目面向 Claude Skill，也能产出给 Codex 等工具使用的 Prompt；由当前 Agent 执行，无独立上下文隔离。 |
| **GitHub Prompt Optimizer Skill** <small>(github/awesome-copilot)</small> | Agent Skill；将粗糙想法或现有 Prompt 转换为单条可直接复制发送的完整 Prompt。 | [Skill 源码](https://github.com/github/awesome-copilot/blob/main/skills/prompt-optimizer/SKILL.md) · [所属仓库](https://github.com/github/awesome-copilot) | 41,408 | 收录于 GitHub 官方组织的社区资源仓库；Stars 属于整个仓库，不是此 Skill 单独的验证结果。 |

## 1. Prompt Optimizer：独立模型驱动的优化服务

**定位。** 一个完整的 Prompt 优化应用，支持网页、桌面端、浏览器扩展及 MCP Server。它不仅可以重写 Prompt，还提供模板、测试和版本化使用场景；但这些应用功能**并未全部通过 MCP 暴露**。

### 优化原理

采用 **LLM-as-Optimizer**：把待优化的 Prompt 与预设优化模板组合，交给**独立配置的 LLM** 生成改写结果。

```text
Codex / 其他 MCP 客户端
  └─ 调用优化工具，显式传入 prompt 等参数
       └─ Prompt Optimizer MCP Server
            └─ 参数校验、选择优化模板
                 └─ Core PromptService
                      └─ 独立模型服务（云端 API 或兼容的本地模型）
                           └─ 返回优化文本 → MCP → 主 Agent
```

MCP Server 在 `packages/mcp-server/src/index.ts` 中注册了三个工具：

| MCP 工具 | 主要输入 | 实际用途 |
| --- | --- | --- |
| `optimize-user-prompt` | `prompt`（必需）、`template`（可选） | 明确用户任务、补充约束并改善表达。 |
| `optimize-system-prompt` | `prompt`（必需）、`template`（可选） | 优化角色设定、行为要求和系统级指令的组织方式。 |
| `iterate-prompt` | `prompt`、`requirements`（均必需）、`template`（可选） | 按指定问题或新要求定向修改现有 Prompt。 |

三个工具调用项目已有 Core 服务执行优化；调用结果作为文本返回给客户端。**MCP 工具不提供“自动获取完整会话历史”的参数或机制**：如果需要结合历史决策，必须先由宿主 Agent 从自己可见的会话中提炼上下文，再作为 `prompt` 等文本参数显式传入。这也意味着宿主未传入的信息，优化服务无法凭空获知。

### 接入方式与资源边界

- MCP Server 支持 **Streamable HTTP / stdio**。官方 Docker 示例将服务暴露在 `http://localhost:8081/mcp`；Codex 可在服务已启动、已配置模型时使用 `codex mcp add prompt-optimizer --url http://localhost:8081/mcp` 连接。实际端口按部署配置调整。
- MCP 需要独立配置可工作的模型提供商（API Key）或兼容的本地模型端点，例如 Ollama；**不能把 Codex 的 ChatGPT 订阅额度直接当作该 MCP 的模型 API 额度**。
- Prompt 优化请求发生在独立模型服务中，减少了主 Agent 直接执行“如何重写”的工作，但 MCP 的调用记录及返回文本仍进入主会话上下文，**不等于主会话完全无污染**。
- 它是**按工具调用触发**，不是用户每次提交输入时自动拦截、替换。网页端提供的多版本测试、模型对比等能力，也不等于三个 MCP 工具都具备相同接口。

**适用：** 维护反复使用的 Agent 指令、系统 Prompt、团队规范，以及需要独立模型执行和定向迭代的 Prompt 资产。

**不适用：** 期望“正常输入一句话，Codex 自动读取全部历史并无感重写后再执行”，且不愿配置额外模型服务的场景。

**许可证：** AGPL-3.0；在分发修改版或提供网络服务时应重新核对许可义务。本索引只链接原项目，不复制其源码。

**核查入口：** [MCP 服务源码](https://github.com/linshenkx/prompt-optimizer/blob/develop/packages/mcp-server/src/index.ts) · [MCP 使用指南](https://github.com/linshenkx/prompt-optimizer/blob/develop/docs/user/mcp-server.md) · [主项目 README](https://github.com/linshenkx/prompt-optimizer/blob/develop/README.md) · [Codex MCP 接入参考](https://developers.openai.com/learn/docs-mcp)

## 2. Prompt Master：当前 Agent 执行的规则驱动式重写

**定位。** 一个以 `SKILL.md` 为核心、配有 `references/templates.md` 的 Prompt Engineering Skill。它**不是独立的优化服务器**，也没有单独的上下文检索或长期记忆服务。其仓库主要给出 Claude Skill 安装方法，但可以生成供 Codex、Claude Code、Cursor 等目标工具使用的 Prompt；“能生成适配 Codex 的 Prompt”不等同于“已在所有 Codex 宿主版本实测安装”。

### 优化原理

当用户明确请求“生成 / 修改 / 优化 Prompt”时，宿主 Agent 按 Skill 规则完成以下步骤：

1. **识别目标工具与意图。** 确定 Prompt 最终供哪个模型或 Agent 使用，提取任务、目标工具、输出形式、约束、输入、会话上下文、受众、成功标准和示例等 **9 个维度**。
2. **诊断原始 Prompt。** 检查含糊任务动词、缺乏验收条件、文件范围不清、忽略既定决策、无停止条件等问题。README 将其归纳为 **37 类缺陷模式**；这是项目提供的规则集合，不是经独立评测证明的缺陷检出率。
3. **按目标工具选择模板。** 从 `references/templates.md` 中按需读取匹配模板，例如简单任务的 RTF、代码变更的 File-Scope、自主 Agent 的 ReAct + Stop Conditions、复杂 OpenAI 任务的 Task Brief。仓库列出 **14 种模板**，不要求每次全部加载。
4. **用已知上下文补齐必要信息。** 对当前会话中明确记录的技术栈、架构决策、既有约束、失败尝试，可整理为生成 Prompt 中的 `Memory Block`；缺失关键事实时至多提出 3 个澄清问题。此处“记忆”是**把当前可见历史重述进输出**，不是在后台读取独立记忆数据库。
5. **压缩并交付。** 删除不必要的说明，输出面向目标工具的单条可复制 Prompt，并简述优化方向。

```text
用户显式请求优化 Prompt
  └─ 当前 Agent 按需读取 SKILL.md
       └─ 从当前可访问的对话内容提取约束与决策
            └─ 按任务类型读取 references/templates.md 中相关模板
                 └─ 当前 Agent 自行推理、重写 → 输出 Prompt
```

### 上下文与执行边界

- **上下文来源：** 宿主 Agent 已能看到的会话消息、用户提供的材料及已获授权读取的资源；Skill 本身不保证获得被截断、压缩或位于其他会话的历史。
- **模型资源：** 通常不需要另外的 Prompt 优化 API Key；由当前 Agent 模型完成优化，因此仍消耗该 Agent 的 Token / 会话额度。
- **上下文隔离：** 没有内置 Subagent 或独立上下文。加载规则、输出优化稿及相关交互会增加主会话内容，可能造成任务上下文膨胀；但不意味着每次调用必然降低质量。
- **触发方式：** Skill 描述明确限制在用户要求 Prompt 生成、改写或优化时触发，**不是默认重写每条聊天输入**。
- **使用时需确认：** 生成 Prompt 中出现的文件路径、模型能力、技术栈、停止条件等，必须与实际环境一致，不能仅凭模板推定事实。

**适用：** 希望把简短需求转换成面向 Codex / Claude Code 的可复用执行指令，并从当前会话带出关键决策用于**下一次会话或另一个 Agent**。

**不适用：** 强调零额外主会话信息、自动静默预处理、独立执行上下文的场景。

**许可证：** MIT。安装时按目标 Agent 支持的 Skills 机制处理，保留 `SKILL.md` 和所需的 `references/` 文件；不要仅复制仓库首页的描述文本。

**核查入口：** [SKILL.md](https://github.com/nidhinjs/prompt-master/blob/main/SKILL.md) · [模板库](https://github.com/nidhinjs/prompt-master/blob/main/references/templates.md) · [README / 官方安装说明](https://github.com/nidhinjs/prompt-master/blob/main/README.md)

## 3. GitHub Prompt Optimizer Skill：单条可发送 Prompt 的指令式生成

**定位。** GitHub 官方组织维护的 `github/awesome-copilot` 社区资源仓库中收录的 `skills/prompt-optimizer/SKILL.md`。这是一项**指令型 Skill**，不是 MCP 服务、独立 App 或厂商模型。仓库由 GitHub 组织维护，但不能据此认定该单项 Skill 经 GitHub 或 OpenAI 做过独立效果认证。

### 优化原理

它把“粗略想法 / 现有 Prompt”转换为**一条无需用户补填占位符、可直接发往聊天界面的 Prompt**。主要依靠当前 LLM 按 `SKILL.md` 执行重写规则：

1. **提取目标与缺口：** 明确产出目标、读者或使用者、输入、约束、格式、示例及成功条件。
2. **区分两种输入：**
   - **已有实际材料：** 将用户提供的代码、文本、问题或相关事实直接整合到优化后的 Prompt 中；
   - **只有任务类型、没有具体材料：** 生成一条完整的启动指令，让目标 LLM 在下一轮向用户索取必需输入，而不是留下需要手工填写的占位符。
3. **按任务复杂度组织指令：** 简单任务使用短指令；复杂任务按需使用角色约束、明确范围、示例、XML 分区、验证条件等结构。
4. **进行输出自检：** 检查是否仍有占位符、是否偏离用户实际意图，并只输出一个可复制的代码块。

```text
用户要求优化 Prompt
  └─ 当前 Agent 加载 GitHub Skill 指令
       └─ 判断是否已有实际输入材料
            ├─ 有：将材料与执行要求合并
            └─ 无：形成可直接启动、会追问具体输入的指令
                 └─ 当前 Agent 生成唯一的最终 Prompt
```

### 上下文与执行边界

- **上下文来源：** 当前宿主 Agent 已可见的消息和用户明确给出的输入；没有额外会话读取器、跨会话存储或独立知识库。
- **模型资源：** 由当前 Agent 生成，不要求单独配置优化模型 API；仍消耗当前 Agent Token / 额度。
- **上下文隔离：** 无内置隔离机制。Skill 规则和生成结果在主会话运行，与 Prompt Master 存在相同类型的主会话上下文占用问题。
- **触发方式：** 用户明确要求优化、重写、整理成 Prompt，或清楚表达“要写一条发给另一个 LLM 的指令”时触发；不自动改写普通任务请求。
- **使用边界：** 主要针对聊天界面中的单条用户消息，不负责 API 参数、模型部署、自动执行或验证优化后的任务结果。

**适用：** 想快速拿到一条可复制 Prompt，尤其是把笼统意图转成下一轮 Agent/LLM 可接收的明确任务说明。

**不适用：** 需要模型厂商专用的复杂规则路由、持续的自动输入改写、主会话隔离和独立 Prompt 测试平台的场景。

**许可证：** 所属 `github/awesome-copilot` 仓库采用 MIT；安装或改编前仍应核对目标版本的文件说明。

**核查入口：** [原始 SKILL.md](https://github.com/github/awesome-copilot/blob/main/skills/prompt-optimizer/SKILL.md) · [所属仓库](https://github.com/github/awesome-copilot)

## 三者的架构差异与选择

| 对比项 | Prompt Optimizer（MCP） | Prompt Master（Skill） | GitHub Prompt Optimizer（Skill） |
| --- | --- | --- | --- |
| 谁执行优化 | 独立配置的 LLM | 当前主 Agent 的模型 | 当前主 Agent 的模型 |
| 优化逻辑放在哪里 | MCP Server + Core 服务 + 优化模板 | `SKILL.md` + 按需读取的模板库 | 单个 `SKILL.md` 中的规则 |
| 上下文从哪里来 | 由宿主显式传给 MCP 的文本 | 当前 Agent 可见上下文 | 当前 Agent 可见上下文 |
| 是否原生跨会话记忆 | 否 | 否 | 否 |
| 是否需要额外模型配置 | 需要外部 API 或本地模型服务 | 通常不需要 | 通常不需要 |
| 是否完全隔离主会话 | 否：外部计算，但结果回传主会话 | 否 | 否 |
| 是否默认拦截每轮输入 | 否 | 否 | 否 |
| 特别适合 | 独立优化服务、反复迭代、系统 Prompt | 面向 Agent 的复杂执行指令与决策承接 | 快速生成可直接发送的单条 Prompt |

**使用建议：** 三者可以作为**不同职责的候选资源同时收录**，不必指定全局默认项。需要独立优化服务时选择 Prompt Optimizer；需要适配 Codex 等编码 Agent、强调现有会话决策时选择 Prompt Master；需要简单且可立即复制的 Prompt 时选择 GitHub Skill。三者都**尚未单独解决“自动截获输入 → 自行读取完整历史 → 在独立上下文中重写 → 无感交给主 Agent 执行”**这一完整需求。

## 使用与安全提示

1. 本页仅收录**外部链接**。MCP Server、第三方 Skill 和运行依赖须由使用者按宿主平台文档**另外安装与配置**；不应把这个索引文件视为可执行的 Skill。
2. 传给外部优化模型的 Prompt 可能包含代码、内部设计或对话摘要。只有在确认提供商、数据处理边界与授权范围后才应传输；必要时脱敏或使用受控本地模型。
3. 两种 Skill 的规则属于当前 Agent 的输入内容，并不能提升其系统权限、解锁历史记录或保证注意力隔离；应避免在长期主会话里频繁重复加载不必要的优化工作流。
4. 不要将 GitHub Stars、仓库中列出的模板数量或作者描述等同于客观优化效果。本次仅核验公开实现与文档，未进行 Prompt 质量 A/B 测试或 Codex / DeepSeek Harness 兼容性实测。
5. 上游项目更新可能改变接口、触发规则及模型支持；正式使用前复查上述源码、安装说明和许可证。DeepSeek Harness 是否能够原样加载这两种 Skill，取决于其 Skill/插件机制，本页不作兼容性保证。

**来源与版权：** 第三方工具、Skill 的版权和许可证均归原项目管理。本索引以链接方式指向原始资料，不复制、安装、修改或重新分发其源码。关于 MCP 与 Skill 的机制差异，也可参考 [OpenAI Skills 与 MCP 说明](https://developers.openai.com/plugins/concepts/skills)。
