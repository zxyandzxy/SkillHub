# 个人学习档案如何支持四类任务

## 一、从决策反推需要读什么

一名读者请教倒排索引时，讲解只需了解其已熟悉的例子。准备复查同一个知识点时，评估者还要知道上次出现过哪些提示。若把旧答案放进题干，验证就失去了对独立提取的判断价值。同一份个人档案，在不同任务中应采用不同的读取深度和呈现方式。

| 当前主导任务 | 最少需要的信息 | 影响的决策 |
| --- | --- | --- |
| [知识学习](../../../skills/technical-content/knowledge-learning/SKILL.md) | 背景和已能解释的概念 | 从哪个关系开始、哪些术语需要补充 |
| [系统学习](../../../skills/technical-content/systematic-learning/SKILL.md) | 相关领域与应用主题的入口 | 跨领域引用、主线恢复和深度选择 |
| [能力训练](../../../skills/technical-content/deliberate-practice/SKILL.md) | 近似任务中的真实表现与辅助条件 | 选哪一个动作、保留多少帮助 |
| [掌握验证](../../../skills/technical-content/learning-assessment/SKILL.md) | 旧题、旧提示、独立表现及适用条件 | 更换材料、限制提示、确定可比范围 |

## 二、为什么要分开保存观察与判断

[Universal Diagnostic Tutor](https://github.com/SenmuuuuW/universal-diagnostic-tutor-skill/blob/main/skills/universal-diagnostic-tutor/references/mastery_and_decision.md#L7-L42) 把解释、练习和可以确认的掌握分开。[AI Study Agent](https://github.com/lynote-ai/ai-study-agent/blob/main/skills/ai-tutor/SKILL.md#L72-L86) 区分刚讲完的答题和后续独立检查。这些公开规则给出两种可执行的证据区分方法，不能直接推断个人效果。

[Roediger 与 Karpicke（2006）](https://pubmed.ncbi.nlm.nih.gov/16507066/) 在文章学习中观察到即时表现与延迟保持的差异。[Pan 与 Rickard（2018）](https://pubmed.ncbi.nlm.nih.gov/29733621/) 的综述显示提取练习后的迁移受任务关系等条件影响。这支持在摘要中保留作答时间、任务条件和辅助信息。研究没有规定档案结构或统一保存时间。

例如，某人解释了同一算法两次，第一次刚读过示范，第二次在新题中自行选用。只有第二次直接涉及自主选择。专题状态应指向各自的依据，不能通过数文档、统计练习次数或平均等级来估计掌握程度。

## 三、写入权限与文件组织

成文、归档、更新个人状态分别对应三项意图。将报告交付给学习者不需要改变历史；把它放入指定知识目录也只影响正文与导航。只有本人主动指定更新档案时，才提炼个人状态。一个对话中曾经允许过更新，并不产生长期授权。默认不写候选记录，也不主动询问是否更新。

核心档案保存已确认且跨场景有效的信息。专题档案维护当前判断，历史摘要保留其证据与边界。领域目录维护通用正文，应用主题只解释组合关系与实际取舍。索引给出入口，避免复制需要持续同步的状态字段。档案不可用时，已有学习任务仍能完成。

## 四、如何形成执行规则

依据 [Agent Skills 规范](https://agentskills.io/specification) 拆分[档案入口](../../../skills/technical-content/learner-profile/SKILL.md)、[定位与选读](../../../skills/technical-content/learner-profile/references/storage.md)和[授权写入](../../../skills/technical-content/learner-profile/references/write.md)。[通用协作规则](../../../config/AGENTS.md)只说明如何发现个人配置。具体私有仓库地址只在个人环境维护。

四个学习流程分别声明默认只读、当前用途与切换边界。规则缺失时保守处理。实际更新前核对目标和旧版本，再增量维护必要文件。结果检查既要看到应有的变化，也要确认无关档案没有被改动。
