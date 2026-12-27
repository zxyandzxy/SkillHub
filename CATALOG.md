# SkillHub Skills 索引

根据当前任务选择最相关的 Skill，先读取 `SKILL.md`，再按需读取参考资料；不用一次加载全部 Skills。与每项 Skill 同名的 `RESEARCH.md` 解释方法形成的依据。

## 技术内容表达（`technical-content`）

| Skill | 适用任务与触发说明 | 指令 | 研究依据 |
| --- | --- | --- | --- |
| `deliberate-practice` | 陪用户通过专项练习、模拟对话或真实作品改进理解、思考、表达、科研、编程和知识运用等能力。适用于“陪我练”“模拟答辩”“从我的表现找短板并针对性训练”“再来一道变式”“复盘训练并更新实践指南”等。按实际表现调整任务与提示，反馈后让用户重新实践。仅要解释知识、构建知识体系、代写、改稿、排障或独立测评时不主动启动训练。 | [SKILL.md](skills/technical-content/deliberate-practice/SKILL.md) | [RESEARCH.md](research/technical-content/deliberate-practice/RESEARCH.md) |
| `interactive-explainers` | 设计、实现或检查通过滑块、按钮、可视状态、计算和动画解释技术机制的交互式教学内容。只有可控状态变化本身帮助理解算法、系统或科学概念时使用；只有导航、折叠、静态图表的长报告使用 reading-first-reports。 | [SKILL.md](skills/technical-content/interactive-explainers/SKILL.md) | [RESEARCH.md](research/technical-content/interactive-explainers/RESEARCH.md) |
| `knowledge-learning` | 陪学习者通过对话快速了解陌生领域、逐步弄懂概念和机制、结合已有知识理解新技术，或围绕论文与材料追问、回到主线、复述纠偏并生成 HTML 或 Markdown 复习文档。适合“带我了解”“先看全貌”“这里为什么成立”“回到刚才的问题”“听我讲一遍”等学习情境。单次事实查询、纯内容代写、完整课程规划、反复专项训练或独立能力测评不主动启动本流程。以接手现有工程为目标时优先 project-learning。 | [SKILL.md](skills/technical-content/knowledge-learning/SKILL.md) | [RESEARCH.md](research/technical-content/knowledge-learning/RESEARCH.md) |
| `learner-profile` | 为知识学习、系统学习、能力训练与掌握验证提供个人学习档案的只读背景、专题检索和上下文恢复。也用于“查学习档案”“接着上次学”“归档这篇笔记”“更新我的学习档案”“只修正某项能力记录”“整理个人知识库”等明确操作。普通任务仅在个性化信息能改变当前决策时读取。生成学习成果、归档文件、更新个人状态分别判断授权。 | [SKILL.md](skills/technical-content/learner-profile/SKILL.md) | [RESEARCH.md](research/technical-content/learner-profile/RESEARCH.md) |
| `learning-assessment` | 通过独立作答、实际任务、变式和延迟复查验证知识或能力的掌握程度。用于“我真的懂了吗”“考考我”“验证我能否独立应用”“根据笔记找认知盲区”“过段时间再测”“按标准判断是否达标”等。默认探查实际掌握边界，区分独立表现、辅助后表现和未验证内容。单纯讲解、组织知识体系、持续陪练、代做或仅评审作品时不主动启动个人测评。 | [SKILL.md](skills/technical-content/learning-assessment/SKILL.md) | [RESEARCH.md](research/technical-content/learning-assessment/RESEARCH.md) |
| `popular-science-content` | 面向青少年及非专业公众策划、研究、创作、重写和审核科普及通识知识内容，或在核实授权后将优质文章原文保真地制作成本地 HTML。适用于学习科学、语言文化、文学历史、数学自然科学、科技工程、自然与世界知识、逻辑推理等领域的图文文章、科普故事和富媒体解释；涉及选题、资料调查、内容主线与认知路线、自然语言表达、证据核查、图片音视频、交互与网页阅读体验时使用。仅做专业技术教程、纯网页排版、独立交互程序或学术论文时优先使用相应专项 Skill。 | [SKILL.md](skills/technical-content/popular-science-content/SKILL.md) | [RESEARCH.md](research/technical-content/popular-science-content/RESEARCH.md) |
| `project-learning` | 面向已有软件、AI 系统或科研工程项目，制定技术学习路线，讲解业务动机、方案推导、关键机制、算法及数据演化，并将经过理解与讨论的内容整理为可独立复习的专题学习文档。用于接手陌生项目、系统性学习源码与设计、回顾项目技术细节或审查已有项目学习材料；不以逐文件源码导览、开发工作清单或面试题库代替机制学习。 | [SKILL.md](skills/technical-content/project-learning/SKILL.md) | [RESEARCH.md](research/technical-content/project-learning/RESEARCH.md) |
| `reading-first-reports` | 创建、修改或检查可独立阅读的长篇 HTML 技术报告、研究总结与交互较少的在线文档，处理目录、深链接、引用、响应布局和打印 PDF。读者主要沿连续正文理解内容时使用；逐页演示选择 technical-presentations，状态驱动教学选择 interactive-explainers。 | [SKILL.md](skills/technical-content/reading-first-reports/SKILL.md) | [RESEARCH.md](research/technical-content/reading-first-reports/RESEARCH.md) |
| `systematic-learning` | 围绕实际应用系统学习一个领域、学科或复杂技术体系。自顶向下建立全领域知识地图，区分重点学习和只需了解的内容，从开始就维护总览及父子文档，随专题学习自底向上整合、修正和收尾。适用于“我想系统学习……”“先建立完整知识框架”“把这篇笔记纳入知识树”“重整这一分支”等。单点概念讲解优先 knowledge-learning，接手具体工程优先 project-learning。仅要排课、资料清单、专项练习或测评时不启动建树。 | [SKILL.md](skills/technical-content/systematic-learning/SKILL.md) | [RESEARCH.md](research/technical-content/systematic-learning/RESEARCH.md) |
| `technical-interview-preparation` | 基于真实软件工程、AI 或计算机科学科研项目及候选人简历，准备技术面试的项目口述介绍、首轮面试问答、多轮技术追问及复习材料；也用于审核和改进现有面试稿或模拟项目面试。按面试官当前已知信息预测问题，核实回答的技术机制、论证、研究证据及个人贡献。不负责通用刷题、虚构项目经历或未经验证的成果包装。 | [SKILL.md](skills/technical-content/technical-interview-preparation/SKILL.md) | [RESEARCH.md](research/technical-content/technical-interview-preparation/RESEARCH.md) |
| `technical-presentations` | 策划、制作与修订论文讲解、科研进展、工作汇报、答辩、产品介绍和专题分享等演示内容。用于与用户讨论选题、提炼观点、设计叙事主线、核实案例与证据、编写可独立阅读的逐页 PPT 文稿、按参考模板制作 PPTX/HTML/PDF，以及根据最终页面撰写可直接朗读的逐页现场讲稿。支持完整共创流程或从已有材料、已有页面直接完成指定阶段；不强制生成文件或讲稿。 | [SKILL.md](skills/technical-content/technical-presentations/SKILL.md) | [RESEARCH.md](research/technical-content/technical-presentations/RESEARCH.md) |
| `technical-resume-writing` | 撰写、重组或审核软件工程、AI、计算机科学等技术岗位简历中的实习经历、项目经历及科研经历；从真实项目资料、个人分工和实验结果中挖掘技术贡献，组织问题背景、方法创新、研究过程与量化证据，压缩为可直接使用的简历条目。适用于项目贡献提炼、简历技术内容修改、实习与项目栏目分工及技术主张核查。不负责虚构经历、设计新实验或生成面试题库。 | [SKILL.md](skills/technical-content/technical-resume-writing/SKILL.md) | [RESEARCH.md](research/technical-content/technical-resume-writing/RESEARCH.md) |
| `technical-writing` | 撰写、重组或精修技术文章、教程、概念解释、领域综述及论文面向工程读者的改写；涉及读者先备知识、贯穿实例、来源保持和技术说明时使用。面向学术投稿的正文改写使用 academic-writing。 | [SKILL.md](skills/technical-content/technical-writing/SKILL.md) | [RESEARCH.md](research/technical-content/technical-writing/RESEARCH.md) |

## 学术成果（`academic-writing`）

| Skill | 适用任务与触发说明 | 指令 | 研究依据 |
| --- | --- | --- | --- |
| `academic-writing` | 为计算机科学与软件工程研究论文撰写、重组、修改或精修摘要、引言、相关工作、方法、实验、结果、讨论及结论。适用于投稿论文的论证组织、段落写作、学术英文、LaTeX 局部编辑和全文主张一致性检查；不负责独立审稿、审稿回复、生成研究数据或重做实验设计。 | [SKILL.md](skills/academic-writing/academic-writing/SKILL.md) | [RESEARCH.md](research/academic-writing/academic-writing/RESEARCH.md) |
| `independent-paper-review` | 对计算机科学论文进行独立学术评审、投稿前审查、修订版本评审或模拟审稿，判断问题价值、原创性、技术有效性、实验设计、证据强度与表达质量。用户明确要求评审、审稿人视角或论文准备度判断时使用；普通正文修改用 academic-writing，数值引用专项核查用 research-integrity-audit。 | [SKILL.md](skills/academic-writing/independent-paper-review/SKILL.md) | [RESEARCH.md](research/academic-writing/independent-paper-review/RESEARCH.md) |
| `paper-revision-response` | 分析期刊或会议审稿意见、确定论文修改策略、检查补充证据、生成作者可审阅的 LaTeX 原文/改后对照与双语译文，并撰写逐条审稿回复。仅在实际收到审稿意见或准备大修、Rebuttal、Response Letter 时使用。 | [SKILL.md](skills/academic-writing/paper-revision-response/SKILL.md) | [RESEARCH.md](research/academic-writing/paper-revision-response/RESEARCH.md) |
| `research-figures-tables` | 规划、制作或修改计算机科学和 AI 研究论文的动机/案例图、方法架构与数据流图、实验曲线、统计图、消融表及 LaTeX 表格。适用于整篇论文的图表规划、公开论文图表研究、可编辑源制作、图表与正文核对、真实排版下的视觉检查。按研究主张与原始证据选择表达方式；不设计新实验、不修改统计协议，也不凭生成式图像创造精确数据或方法拓扑。 | [SKILL.md](skills/academic-writing/research-figures-tables/SKILL.md) | [RESEARCH.md](research/academic-writing/research-figures-tables/RESEARCH.md) |
| `research-integrity-audit` | 核对学术稿件的引用、主张、实验数字、样本量、指标、统计单位、图表、配置和原始结果，发现可定位的证据不一致。请求核查论文事实、实验数值或投稿前诚信检查时使用；广泛文献综述与整体学术审稿由其他 Skill 承担。 | [SKILL.md](skills/academic-writing/research-integrity-audit/SKILL.md) | [RESEARCH.md](research/academic-writing/research-integrity-audit/RESEARCH.md) |

## 科研工作流（`research`）

| Skill | 适用任务与触发说明 | 指令 | 研究依据 |
| --- | --- | --- | --- |
| `dataset-benchmark-engineering` | 构建或实质性扩展科研数据集、Benchmark、标注、评估任务或知识资产，覆盖来源版本、质量核验、测试有效性、数据泄漏、许可、信息可见性和发布边界；简单复用现成数据集不触发完整构建流程。 | [SKILL.md](skills/research/dataset-benchmark-engineering/SKILL.md) | [RESEARCH.md](research/research/dataset-benchmark-engineering/RESEARCH.md) |
| `experimental-analysis` | 分析真实科研实验结果与消融，核查任务单位、分母、配对、失败/缺失和统计口径，回答 RQ、解释效应与不确定性、检查机制证据及反例，形成有边界的论文结论；不修改正式实验协议。 | [SKILL.md](skills/research/experimental-analysis/SKILL.md) | [RESEARCH.md](research/research/experimental-analysis/RESEARCH.md) |
| `literature-research` | 围绕计算机科学或软件工程问题检索、核验、筛选和深读学术文献；需要寻找最近工作、检查论文发表状态、追踪引文、比较方法机制或建立有出处的综述时使用。不会独自宣告研究 Idea 全球首创。 | [SKILL.md](skills/research/literature-research/SKILL.md) | [RESEARCH.md](research/research/literature-research/RESEARCH.md) |
| `research-design` | 把选定的科研 Idea 转化成可执行的研究问题、主张—证据对应、Baseline、公平比较、数据与指标、统计单位、消融和正式实验协议；用于实验设计或复核，不负责实际运行或在见到正式结果后更改研究口径。 | [SKILL.md](skills/research/research-design/SKILL.md) | [RESEARCH.md](research/research/research-design/RESEARCH.md) |
| `research-engineering` | 实现科研方法与 Baseline、复现代码、执行 Pilot 或经授权的正式实验、诊断实验故障并保存可追溯原始结果；重视协议保真、稳定实验身份、失败记录和中断恢复，不自行更改研究方案或解释论文主张。 | [SKILL.md](skills/research/research-engineering/SKILL.md) | [RESEARCH.md](research/research/research-engineering/RESEARCH.md) |
| `research-ideation` | 依据真实问题、已核验文献与现有方法不足，形成或反向挑战计算机科学研究 Idea；适用于研究空白分析、创新机制、Idea 筛选、最近竞争工作比较、可证伪预测与低成本可行性判断。完整实验协议交给 research-design。 | [SKILL.md](skills/research/research-ideation/SKILL.md) | [RESEARCH.md](research/research/research-ideation/RESEARCH.md) |

## 软件工程（`software-engineering`）

| Skill | 适用任务与触发说明 | 指令 | 研究依据 |
| --- | --- | --- | --- |
| `clean-code-guide` | 编写、修改或重构代码时采用小而完整的改动、适当抽象、清晰职责和实际证据；适用于编码实现、局部重构和变更后自查。仅处理任务相关内容，不自动开展全仓资产治理或专项安全审计。 | [SKILL.md](skills/software-engineering/clean-code-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/clean-code-guide/RESEARCH.md) |
| `code-review-guide` | 对代码、Pull Request、提交或工作区差异进行只读评审，检查是否符合真实需求、引入哪些工程风险，以及测试与交付证据是否充分；也用于核查收到的评审意见。评审本身不授权自动修改、提交或合并。 | [SKILL.md](skills/software-engineering/code-review-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/code-review-guide/RESEARCH.md) |
| `debugging-guide` | 程序报错、测试失败、偶发故障、功能回归或异常性能现象需要定位原因和修复时使用，遵循复现、观测、可证伪假设、最小修复与回归验证。预防性的超时幂等和恢复设计使用 reliability-guide；已证实瓶颈的专项优化使用 performance-guide。 | [SKILL.md](skills/software-engineering/debugging-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/debugging-guide/RESEARCH.md) |
| `design-guide` | 设计软件新模块、重要接口和数据边界，审查真实架构、比较重大方案、安排可验证实施增量；用于系统设计、架构演进和跨阶段开发计划。简单局部修复无需启动完整设计流程。 | [SKILL.md](skills/software-engineering/design-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/design-guide/RESEARCH.md) |
| `performance-guide` | 当用户要求定义性能目标、分析延迟和吞吐量、建立基线、使用 profiler 定位瓶颈或证明优化收益时使用。要求可比较的工作负载与真实测量，不把普通代码清理升级为性能项目；未定位的异常卡顿先由 debugging-guide 排障。 | [SKILL.md](skills/software-engineering/performance-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/performance-guide/RESEARCH.md) |
| `project-handoff-guide` | 开发任务跨会话、长时间中断、换 Agent、阶段交接或需要恢复 Git 工作现场时使用，提取关键决定、真实进度、验证状态与下一步，并对照实际仓库核查。只负责状态交接，不负责周期性的全仓文件清理。 | [SKILL.md](skills/software-engineering/project-handoff-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/project-handoff-guide/RESEARCH.md) |
| `project-maintenance-guide` | 梳理与治理长期软件仓库中重复、失效或过时的文档、测试、脚本、配置、生成物和研究产物，决定保留、更新、合并、隔离、归档或安全删除；适用于有明确范围的项目资产维护，不替代普通代码局部清理。 | [SKILL.md](skills/software-engineering/project-maintenance-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/project-maintenance-guide/RESEARCH.md) |
| `reliability-guide` | 设计或检查软件遇到网络、存储、并发和外部服务故障时的错误语义、资源清理、超时、有限重试、幂等、补偿、降级与恢复。预防性可靠性工作时使用；已发生而原因未知的缺陷先用 debugging-guide 定位。 | [SKILL.md](skills/software-engineering/reliability-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/reliability-guide/RESEARCH.md) |
| `requirements-guide` | 产品目标、真实用户场景、业务规则、范围或验收条件存在影响实现的重要歧义时使用，调查事实、按决定依赖澄清关键问题，并形成可确认和可验证的需求。明确的小修复无需重新访谈；系统架构与编码由其他 Skill 负责。 | [SKILL.md](skills/software-engineering/requirements-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/requirements-guide/RESEARCH.md) |
| `security-privacy-guide` | 功能触及认证授权、用户数据、文件和数据库、外部接口、敏感日志、秘密、依赖风险或个人隐私时使用。根据资产与信任边界选择必要控制并进行风险相称的负面验证；普通低风险文案修改不需要全面安全审计。 | [SKILL.md](skills/software-engineering/security-privacy-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/security-privacy-guide/RESEARCH.md) |
| `testing-guide` | 依据已确认需求设计、实现和执行软件测试，验证功能、缺陷修复和重构的实际行为；关注独立测试预期、黑盒与白盒互补、集成边界、测试有效性及真实交付证据。无需为每次微小改动强制建立完整测试计划。 | [SKILL.md](skills/software-engineering/testing-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/testing-guide/RESEARCH.md) |
| `ui-ux-guide` | 设计、修改或审查真实用户界面、交互流程、视觉层级、界面文案、组件状态、响应布局和无障碍体验时使用。以用户实际任务和目标平台为依据，并通过运行页面检查；不负责整体系统架构或将启发式评价冒充用户研究。 | [SKILL.md](skills/software-engineering/ui-ux-guide/SKILL.md) | [RESEARCH.md](research/software-engineering/ui-ux-guide/RESEARCH.md) |

共 **36** 项 Skill。

如需安装，请将完整 Skill 目录（包括 `references/` 等配套文件）放入目标 Agent 支持的 Skills 位置。如何通过常驻规则按需发现本索引，参见 [config/AGENTS.md](config/AGENTS.md)。
