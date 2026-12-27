# 如何判断学习者能独立做到哪一步

## 一、同一个正确答案能支持哪些判断

在一次模拟代码评审中，要求对列表去重并保留首次出现的顺序。AI 提议先去重再排序。学习者设计输入 `[3, 1, 3]`，预期输出 `[3, 1]`，实际得到 `[1, 3]`，因此拒绝改动。

若目标是验收这次改动，学习者已给出了足以拒绝它的反例。若目标是独立实现正确算法，还缺少本人编写与验证程序的表现。若用例由 AI 提供，则还需区分学习者做了哪些判断。给一次作答贴上笼统的“已掌握”，会把不同目标合并在一起。

因此先确定待判断的动作和允许的资源，再选任务，最后回到可核对的证据。探索式验证允许逐步发现边界。标准明确时按既定要求判断，避免把额外的进阶难题变成达标门槛。

## 二、从公开实现中选择交互规则

沿用前期横向调研的样本，比较同一个判断在不同指令中如何处理。仓库热度只用于发现样本，以下做法的适用性仍要在真实交互中检查。

| 判断问题 | 可核对的设计依据 | 本设计的取舍 |
| --- | --- | --- |
| 何时算独立表现 | [Unassisted Evidence Checkpoint](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/unassisted-evidence-checkpoint/SKILL.md#L82-L132) 说明独立尝试的条件并更换题面 | 保留第一次作答，用户可随时求助，单独描述提示后的表现 |
| 如何看待刚学完的正确回答 | [AI Study Agent](https://github.com/lynote-ai/ai-study-agent/blob/main/skills/ai-tutor/SKILL.md#L72-L86) 区分即时检查和后续新题 | 承认当下理解的证据，延迟复查时不提前重讲，不设统一复习周期 |
| 新情境答对说明什么 | [Transfer Bridge](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/transfer-bridge/SKILL.md#L74-L108) 区分原情境、相近情境和更远的应用 | 先核对新情境是否仍要求相同的关键动作，区分即时迁移与延迟保持 |
| 如何判断自我预期 | [Confidence Calibration Check](https://github.com/GarethManning/education-agent-skills/blob/main/skills/student-learning/confidence-calibration-check/SKILL.md#L80-L112) 允许学习者自愿表达把握 | 只比较本人明确说过的预期与实际表现，允许跳过，不逐题索要数字 |
| 如何保存不确定性 | [Universal Diagnostic Tutor](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill/blob/main/skills/universal-diagnostic-tutor/references/mastery_and_decision.md#L7-L42) 区分讲过、练过、已验证和证据不足 | 反馈分别列出已验证的表现、已暴露的缺口、尚未验证的部分。必要时再用不同任务辨别原因 |

## 三、即时表现、保持与迁移

[Roediger 与 Karpicke（2006）](https://pubmed.ncbi.nlm.nih.gov/16507066/) 在文章学习实验中比较重复学习与回忆测试。间隔五分钟与延迟两天或一周时，两种条件下的相对表现发生变化。测试本身也可能影响此后的记忆。因此应注明时间与此前是否已见题目、收到提示或复习过。该实验没有规定所有知识都必须采用同一时间表。

[Pan 与 Rickard（2018）](https://pubmed.ncbi.nlm.nih.gov/29733621/) 对提取练习后的迁移进行元分析，发现任务之间的关系、提取方式和初次表现都会影响迁移结果。一个人刚才答对了原题，能否在未点名方法的新场景中自主选择并应用，仍需要独立观察。

例如，之前考察能否识别自愿参与调查的样本偏差。换成软件产品调查时，可以保留“是否能把参与者的反馈推广到全部用户”这个判断。若改为计算用户数和请求数的比例，主要考察的已经是统计单位。两题都涉及数据，直接比较成绩却难以解释原能力是否保持。

## 四、什么时候可以给反馈

若用户刚判断新版模型更好，先请其说明依据。如果当即指出两次测量使用了不同测试集，下一题再问如何设计对照，答案中已经包含来自评估者的关键线索。因此将相互依赖的任务放在一个单元内，完成后再集中说明。单元间没有依赖时可以及时反馈。用户主动要求查看答案时直接给出，再收窄后续独立性判断。

L1 初步认识、L2 深入理解、L3 知识内化、L4 迁移创新是本项目的实用描述框架。它们没有统一的心理测量分数，也不能替代对实际完成质量、辅助程度和适用范围的描述。对跨模块知识分别给出结论，对实践能力优先报告实际行为。

## 五、如何形成执行规则

[掌握验证指令](../../../skills/technical-content/learning-assessment/SKILL.md) 按 [Agent Skills 规范](https://agentskills.io/specification) 将五个关键判断放在入口，将任务、证据、延迟复查的例子拆成按需阅读的参考文件。

1. 明确学习者面对什么问题、允许哪些帮助、已有证据能回答什么。默认探索边界，明确目标按标准判断。
2. 大范围先用综合任务，抽样关键依赖，只在局部有疑问时深入。公开说明抽样覆盖范围。
3. 保留无提示作答，区分澄清与引导。相关任务结束后再反馈，允许请求即时讲解。
4. 用等级和具体表现描述掌握边界。无法确定原因时保留假设，避免把未覆盖内容判错。
5. 用时间、条件和新表现更新既有判断。共享个人学习档案统一维护记录与状态，重要文档只按需展示摘要。没有档案时依现有材料继续，不假设已跨会话保存。

如有进一步需求，可从[知识学习](../../../skills/technical-content/knowledge-learning/SKILL.md) 补足具体概念，或由学习者自行选择整理体系、专项训练或暂停。任何后续学习都不构成本次验证的结束条件。
