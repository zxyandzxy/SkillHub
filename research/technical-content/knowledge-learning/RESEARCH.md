# 知识学习中的方向、思考与复习

## 一、研究问题和范围

一位读者初次听说某个概念，可能只想知道它解决什么问题。理解基本含义后，他才会想到要追问具体机制。沿途遇到不懂的前提时，谈话很容易停留在细节，回来时又需要重新梳理推理。即便全程听懂了，仍可能无法在没有提示时独立解释。

这三个问题分别要求控制信息出现的时机、保留分支与主问题的联系、区分跟随讲解与独立表现。下文比较 14 个公开仓库里的教学指令和规则，结合学习研究与对话设计需求提出取舍。仓库热度仅用于发现样本。指令描述的是预期行为，不能据此评定实际教学效果。文中的例子均为说明设计的合成案例。

## 二、同样的教学动作，谁来完成

| 共同任务 | 可复核的设计差异 | 取舍 |
| --- | --- | --- |
| 建立全貌 | [Tutor Setup](https://github.com/bevibing/tutor-skills/blob/main/skills/tutor-setup/SKILL.md#L58-L97) 先组织资料与主题，[ljg-learn](https://github.com/lijigang/ljg-skills/blob/master/skills/ljg-learn/SKILL.md#L13-L44) 从多个角度拆解概念，[BloomTutor](https://github.com/Li-Evan/BloomTutor/blob/main/skills/bloom-tutor/references/syllabus.md#L44-L60) 明确能力和范围 | 让 AI 理清所有必要关系。第一次给出关键关系和探索入口，细节随问题展开 |
| 调整起点 | [AntiVibe](https://github.com/mohi-devhub/antivibe/blob/main/SKILL.md#L65-L99) 压缩已知内容，[AI Engineering](https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/skills/start-learning/SKILL.md#L118-L151) 分开询问动机与诊断水平，[Diagnostic Tutor](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill/blob/main/skills/universal-diagnostic-tutor/SKILL.md#L43-L65) 区分缺前提和能推导 | 先利用现有证据。只在不同答案会改变下一步时澄清 |
| 重建方案 | [PaperForge](https://github.com/FeijiangHan/PaperForge/blob/main/.agents/skills/paper-reading-zh/SKILL.md#L9-L15) 由 AI 推演可能的研究思路，[rederive](https://github.com/EricJujianZou/rederive/blob/master/skills/rederive/SKILL.md#L58-L70) 从原始困难出发，让学习者逐个应对约束 | 看示范和自行提出方案都可取。只把后者计为独立生成的证据 |
| 决定是否停下来问 | [Socrates](https://github.com/bevibing/socrates-skill/blob/main/SKILL.md#L8-L25) 坚持用问题引导，[Learning Opportunities](https://github.com/DrCatHicks/learning-opportunities/blob/main/learning-opportunities/skills/learning-opportunities/SKILL.md#L44-L89) 在预测前停顿，[节奏规则](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill/blob/main/skills/universal-diagnostic-tutor/references/interaction_pacing_protocol.md#L78-L98) 允许短问题直接讲清 | 采用有条件的思考停顿，尊重用户随时要求直答 |
| 应对错误 | [Exam Cram Coach](https://github.com/ZeKaiNie/universal-examprep-skill/blob/main/skills/universal-exam-cram-coach/SKILL.md#L58-L65) 改一个条件，[Good Learning](https://github.com/yoli-mi/good-learning/blob/main/references/daily-study.md#L15-L21) 保留有证据的错因并安排复做，[Tutor Skills](https://github.com/bevibing/tutor-skills/blob/main/skills/tutor/SKILL.md#L45-L65) 用新情境检查旧薄弱点 | 先定位错误，选择一次局部修复。系统性练习另行安排 |
| 判断掌握 | [AI Study Agent](https://github.com/lynote-ai/ai-study-agent/blob/main/skills/ai-tutor/SKILL.md#L72-L86) 将刚学完的检查与之后的表现分开，[Unassisted Checkpoint](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/unassisted-evidence-checkpoint/SKILL.md#L82-L132) 限制独立作答中的帮助，[Diagnostic Tutor](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill/blob/main/skills/universal-diagnostic-tutor/references/mastery_and_decision.md#L7-L42) 区分已讲和已会 | 说明本次观察到了什么，避免推定长期保持或迁移 |

## 三、相关研究能够支持什么

- **先试再看。** [Richland 等，2009](https://pubmed.ncbi.nlm.nih.gov/19751074/) 在阅读实验里观察到先尝试回答问题的收益。对能推一步的学习者，这支持把真实的猜想留到讲解前。材料中全新的事实仍应提供，研究不能推出所有问题都要先反问。
- **把中间关系说出来。** [Bisra 等，2018](https://doi.org/10.1007/s10648-018-9434-x) 汇总了自我解释提示对学习的影响。[Teach-back Evaluator](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/teach-back-evaluator/SKILL.md#L83-L122) 让初学者追问术语和机制。收尾时先听学习者的原话，针对跳步给反馈，避免把简洁表达误判为理解不足。
- **从示范到独立。** [Renkl 等，2002](https://doi.org/10.1080/00220970209599510) 研究逐渐撤去已解步骤后的练习表现，尤其涉及近迁移。[Progressive Hint Ladder](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/progressive-hint-ladder/SKILL.md#L93-L118) 与 [Fading Manager](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/fading-manager/SKILL.md#L88-L106) 分别控制当下帮助和跨次辅助强度。这里采用随表现调整的原则，不移植固定的次数门槛。
- **即时表现与长期保持。** [Roediger 和 Karpicke，2006](https://pubmed.ncbi.nlm.nih.gov/16507066/) 发现短时与延迟条件下，重读和提取练习的相对表现不同。[Pan 和 Rickard，2018](https://pubmed.ncbi.nlm.nih.gov/29733621/) 的元分析也显示迁移受多种条件影响。把初步认识、深入理解、知识内化、迁移创新作为可选择的目标，避免把一次正确回答换算成统一分数。
- **监控与反馈。** [Panadero，2017](https://doi.org/10.3389/fpsyg.2017.00422) 综述计划、监控与反思等自我调节过程。[Wisniewski 等，2020](https://doi.org/10.3389/fpsyg.2019.03087) 指出反馈所含信息影响效果。反馈应指向具体判断和可修正动作，不能把用户追问直接解释为知识缺陷。

## 四、两个需要单独处理的设计问题

### 4.1 如何带着分支的结果回去

[AI Engineering](https://github.com/rohitg00/ai-engineering-from-scratch/blob/main/skills/learn/SKILL.md#L137-L155) 记录临时改学的主题，[Diagnostic Tutor](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill/blob/main/skills/universal-diagnostic-tutor/references/continuity.md#L60-L80) 压缩长对话，[SRL Session Wrapper](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/srl-session-wrapper/SKILL.md#L111-L137) 在中途核对目标。这些方法解决了恢复位置的一部分问题。要恢复思考，还需要知道当时为何绕行，以及刚才的结论将改变哪一步判断。

例如，学习者想知道缓存能否独立承担去重，沿途研究了淘汰策略。返回时重复列一遍策略名称没有解释其价值。有效的回接是指出“记录可能被淘汰，缓存未命中不能证明请求从未执行”，再据此讨论可靠的去重依据。若决定把淘汰策略改为新主线，则保留原入口，避免反复打断。这个回接规则来自需求分析，实际长期收益尚待使用反馈。

### 4.2 收尾文档怎样减少重新理解的成本

[BloomTutor](https://github.com/Li-Evan/BloomTutor/blob/main/skills/bloom-tutor/references/articles.md#L3-L27) 把学习者阅读中的疑惑用于下一篇内容。这里更重视学习者最终能复原的逻辑顺序。先听其复述，核对术语和证据，保留真正有用的对照与突破点。开头放核心结论和成立条件，其后恢复推理，旁支放在末尾。成文标志这次学习已整理完成，不能代替之后的独立运用。

连续阅读优先沿用 [阅读型技术报告](../../../skills/technical-content/reading-first-reports/SKILL.md) 的结构和交付检查。仅当改变变量或状态有助于理解机制时，按 [交互式技术解释](../../../skills/technical-content/interactive-explainers/SKILL.md) 处理局部演示。对话中的个人背景与原始材料只用于适配，不作为公开示例。

## 五、从证据到执行规则

[知识学习指令](../../../skills/technical-content/knowledge-learning/SKILL.md) 按 [Agent Skills 规范](https://agentskills.io/specification) 分层组织。入口保留七项会影响当前回复的主要判断，分支恢复、参与反馈、文档交付各有独立参考文件。对话不要求学习者逐个选择方法。

| 机制 | 执行时需要保留的判断 |
| --- | --- |
| 学习启动 | 对象、背景、需求清晰度和材料来源分别判断，允许目标演化 |
| 全局认知 | 首次探索同时给出必要关系与后续入口，让学习者选择方向 |
| 渐进交互 | 完成当前认知任务就停，避免把整套例程塞入每轮 |
| 学习导航 | 进入时保留父问题，返回时把分支结论带入下一步 |
| 主动认知 | 识别已有思考，必要时让学习者先试，明确直答时立即回答 |
| 动态调整 | 根据实际表达改变表示方式、深度和帮助强度，区分观察与推测 |
| 学习收尾 | 重要主题默认由学习者先总结，修正后沿已建立的主线交付一篇复习文档 |

长期课程、反复练习、正式测评和共享档案均有独立的职责边界。当前流程不依赖这些能力，未接入持久记录时只根据可见上下文恢复。
