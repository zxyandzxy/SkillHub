# SkillHub

SkillHub 收录面向 AI Agent 的可复用专业 Skills。每个 Skill 提供可执行的任务指导，并配有说明专业方法、证据和设计依据的研究文档。

## 浏览 Skills

从 [CATALOG.md](CATALOG.md) 按任务类型选择 Skill。目录分为五类。

| 类别                                                | 主要任务                                                                                         |
| --------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| [technical-content](skills/technical-content/)       | 技术写作、演示与现场讲稿、阅读型报告、交互解释、项目学习、技术简历与面试准备、科普与通识内容创作 |
| [academic-writing](skills/academic-writing/)         | 论文写作、科研图表、审稿意见处理、独立评审与事实核查                                             |
| [research](skills/research/)                         | 文献研究、Idea、研究与实验设计、数据集、科研工程和结果分析                                       |
| [software-engineering](skills/software-engineering/) | 需求、设计、编码、测试、排障、评审和专项工程质量                                                 |
| [learning](skills/learning/)                        | 学习与能力发展，涵盖[知识学习](skills/learning/knowledge-learning/SKILL.md)、[系统学习](skills/learning/systematic-learning/SKILL.md)、[能力训练](skills/learning/deliberate-practice/SKILL.md)、[掌握验证](skills/learning/learning-assessment/SKILL.md)和[个人学习档案](skills/learning/learner-profile/SKILL.md) |

标准路径为：

```text
skills/<category>/<name>/SKILL.md
research/<category>/<name>/RESEARCH.md
```

`SKILL.md` 说明何时使用、如何执行及任务边界；`references/` 中的专业细节按需读取。对应的 `RESEARCH.md` 说明该领域的实际问题、相关证据和方法选择，并在末章解释这些认识如何形成 Skill 的规则。研究文档面向读者，平时执行任务无需全部加载。

## 外部 Skills 与工具推荐

`external-skills/` 提供按任务分类的第三方 Skill / 工具 **链接索引**，共收录 **144 项**。这些资源不属于本仓库已安装的 Skills，也未复制其源码。Stars 是 GitHub 仓库级参考指标，不是 Skill 效果评分。

| 分类                  | 外部资源索引                                                      | 数量 |
| --------------------- | ----------------------------------------------------------------- | ---: |
| 科研方法              | [查看资源](external-skills/01-research-methods.md)                 |   12 |
| 论文写作与审查        | [查看资源](external-skills/02-paper-writing-review.md)             |   13 |
| Agent 软件工程工作流  | [查看资源](external-skills/03-agent-engineering-workflows.md)      |   21 |
| 软件验证与审查        | [查看资源](external-skills/04-software-verification-review.md)     |   27 |
| 技术演示制作          | [查看资源](external-skills/05-technical-demos.md)                  |   14 |
| 科研图形工具链        | [查看资源](external-skills/06-research-figures.md)                 |   23 |
| 科研资料与 PPT 工具链 | [查看资源](external-skills/07-research-resources-presentations.md) |   31 |
| Prompt 优化与重写     | [查看资源](external-skills/08-prompt-optimization.md)              |    3 |

当前外部资源主要覆盖技术内容表达、学术成果、科研工作流和软件工程。具体能力、依赖与质量提示详见各分类文档；使用前请阅读第三方原始说明并按其许可证和服务条款执行。

## 让 Agent 使用 SkillHub

**方式一：安装到支持 Skills 的 Agent 环境。** 从本仓库复制整个 `skills/<category>/<name>/` 目录到该 Agent 所支持的 Skill 安装位置，保留 `SKILL.md`、`references/` 及其他配套文件。不同 Agent 的路径、注册与自动触发机制可能不同，以目标环境为准。

**方式二：按需从仓库读取。** 将本仓库的实际 GitHub 地址提供给 Agent，并在它实际支持的常驻或项目指令文件中引入 [config/AGENTS.md](config/AGENTS.md) 所列协作原则与发现流程。Agent 优先检查已有 Skills；需要新的专项方法时先读取 [CATALOG.md](CATALOG.md)，再按任务选择对应 `SKILL.md`，必要时加载它引用的参考文件。

`AGENTS.md` 并非所有 Agent 都原生支持。仅给出一个 GitHub 链接，也不保证 Agent 自动访问网络、安装文件或执行远程程序。对于不支持联网或文件访问的环境，先按其官方方式安装适用的 Skill。

本仓库使用相对链接，未预设尚未指定的 GitHub 仓库地址；对外部署常驻指令时应提供实际仓库 URL。

## 维护

新增、修改、移动或删除 Skill 时，同步维护 `SKILL.md`、`agents/openai.yaml`、必要的 `references/` 及对应的 `RESEARCH.md`。简短描述须准确完整，不能直接截断长描述。

`CATALOG.md` 由 Skill 元数据自动生成，不手动编辑。外部资源分类或数量变化时同步更新本页索引。提交前执行以下命令（Python 3.12，标准库）：

```bash
python tools/generate_catalog.py
python tools/generate_catalog.py --check
python tools/validate_repo.py
python -m unittest discover -s tests -p "test_*.py"
```

`--check` 检查目录及索引；`validate_repo.py` 检查仓库内链接、参考文件与研究依据的引用、Agent 元数据必要字段及外部资源统计。GitHub Actions 在 Push 和 Pull Request 时自动执行检查，不自动修改文件。脚本遵循本仓库单行元数据和 Markdown 表格约定，不是完整 YAML/Markdown 解析器；外部链接可用性、描述语义及实际任务质量仍需人工核验。

## 许可

原创内容按 [MIT License](LICENSE) 发布。包含改编来源的 Skill 如有 `THIRD_PARTY_LICENSES.md`，请同时遵守该文件所保留的版权与许可要求。研究文档中的外部论文、网站及社区资源链接属于参考资料，不代表取得其原文、图片或软件的再分发授权。
