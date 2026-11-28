# 研究计划：考试怎么评分，就怎么教

[English](research-plan.en.md) · 中文

暂定题目：**Teach the Way the Exam Is Graded: Problem-First, Formula-Anchored Tutoring as an Open Agent Skill.**（意思是：考试怎么评分，就怎么教——以题目为先、以初始公式为锚的辅导，做成一个开放的 Agent Skill。）本页是把期末极速备考教练（Exam Cram Coach）6 写成论文的计划：我们主张什么、打算怎么检验，以及已经有了什么。

## 主张与贡献

大多数 AI 学习工具做的是重新整理讲义（总结、笔记、闪卡）。考试却是给出一道改了一个条件的题，并且按步骤给分。我们的主张是：一种辅导方式如果按课程自己的题目来排序、每道解答都以初始公式为锚、并反复练习改一个条件的变形题，那么它比按讲义顺序编排的学习材料更能迁移到改过的考题上；而且这种辅导可以由小模型直接基于学生自己的文件来完成。

1. **一个设计案例研究。** 从一个学生在一个学期、五门课程的真实考试中给出的反馈里，提炼出八条教学规则，每条都对应触发它的那次失败，以及相关的学习科学发现（[教学方法](teaching-method.md)）。我们如实地把它定位为基于一名学习者的设计研究，而不是方法普遍有效的证明。
2. **一个开放的实现。** 一个 Agent Skill，加上一个只用标准库的 Python 工具，从原始课程文件生成以题目为先的教学单元：跨文件合并重复的题目，把每段讲义挂到第一个用到它的题目上，公式表锚点，改一个条件的变形题框架，短答案自动判分，逐行按步骤判分的指导，错因追踪，以及精确到页的出处和防范提示注入（prompt injection）的边界。它可以在 Claude Code、Codex、Cursor、Gemini CLI 等环境里，配合小模型和旗舰模型运行。
3. **一项评估**，包括讲解的忠实度（fidelity）、模拟学生向留出变形题（held-out variants）的迁移（含消融实验，ablation），以及一个小规模的真人试点（见下文）。

## 研究问题

- **RQ1，忠实度。** 不同规模的智能体按这个技能讲课时，讲解是否遵守规则：解答从注明出处的公式开始、有第一眼判断、每次回复只讲一道题、覆盖所有题目和讲义段落、不编造出处？
- **RQ2，迁移（模拟）。** 和按讲义顺序编排的笔记相比，学习以题目为先、以公式为锚的讲解，能否提高在留出的、改一个条件的变形题上的按步骤得分（step score）？哪些规则起作用（消融实验）？
- **RQ3，迁移（真人试点）。** 对真实的学生，在延迟进行、没有辅助的测试中，结论是否同样成立？

## 材料

使用带讲义、带解答的习题集和考试的公开课程，由脚本在运行时下载，绝不再分发：MIT OpenCourseWare 6.006（算法，已经用在我们的测试里）、一门电磁学课程和一门概率课程，再加上内置的中文数据结构样例课。我们为每门课构建一个**留出变形题集**：每道考题配三到五道变形题，每道只改一个条件，而且只沿着这门课真实考试会变化的维度去改。变形题由一串前后相接的 prompt（prompt chaining）生成，由第二个模型独立求解，能做数值验证的就做数值验证，最后由人工审核；这借鉴了同构题目（isomorphic problem）生成在可靠性方面的经验（Chen, 2025; Kim, Nam & Jo, 2025）。每道变形题配一份按步骤给分的评分细则（rubric）：初始公式、列式、积分限或所包围的量、结果、单位。

## 实验条件

| | 学生学习的讲解材料 |
|---|---|
| A | 按讲义顺序编排、带总结和要点的笔记（常见的 AI 复习讲义风格；期末极速备考教练 ≤ 5.3） |
| B | 遵守全部规则、以题目为先的讲解（期末极速备考教练 6） |
| B−formula | 同 B，但解答可以从已知结果开始 |
| B−first look | 同 B，但推导前不做预测（第一眼） |
| B−variants | 同 B，但反复练原题，而不是改一个条件的变形题 |
| P | 有效失败（productive failure）的顺序：先尝试每道题，再看讲解（Kapur, 2008; Sinha & Kapur, 2021） |

所有条件的讲解都由同一个智能体、同一个模型、用同样的课程文件生成，所以唯一的区别是方法。

## RQ1：讲解忠实度审查

在每门课上，用从小模型到旗舰模型的几个模型，把技能从头到尾跑一遍（`eval/agent_smoke.py` 已经在做这件事），然后对每一份讲解自动打分，并抽一部分样本人工核对：

- 第一行是公式、并且注明了文件和页码的解答所占比例；
- 有第一眼判断的题目所占比例，以及做了对照核对的比例；
- 引用准确率：被引用的那一页确实包含这条事实；
- 来自 `status` 的覆盖情况：讲过的题目、讲过的讲义段落；
- 每道题的篇幅、编造的命令、编造的出处；
- 变形题对照独立解答的正确率。

这扩展了[模型实测](weak-model-test.md)里已经报告过的智能体会话（Claude Haiku 4.5、Claude Opus 5.5、Gemini flash-lite 和 flash）。

## RQ2：模拟学生

一个“学生”就是一个较弱的模型：它只看到某一个条件下的讲解文字，从不看课程文件，然后闭卷回答留出的变形题。一个自动的按步骤评分器按照评分细则给答案打分；我们在一部分样本上测量它和人工阅卷的一致性（Cohen's κ），因为已知 AI 按步骤评分在细粒度的评分细则上会失灵（Kortemeyer, Nöhl & Onishchuk, 2024）。

主要结果指标：在留出变形题上的按步骤得分。次要指标：目标错误的发生率（往已知结果里代入，而不是重新推导），以及答案里有没有写出初始公式。按课程、按学生模型、按消融条件分别报告，并给出 bootstrap 置信区间。

已知的效度威胁：现有的模拟学生只要被纠正一次，就会放弃原来的错误理解，而且可能表现得过于能干（Do, Sonkar & Sachan, 2026; Käser & Alexandron, 2024）。因此我们使用较弱的学生模型，把它们的上下文限制在讲解文字之内，并把 RQ2 的结果当作提示性的证据来呈现：它是开展 RQ3 的理由，而不是 RQ3 的替代品。

## RQ3：真人试点

在一到两门课里招募 20–40 名学生，采用被试内交叉设计（within-subject crossover），使用两个难度相当的章节（一章用条件 A，另一章用条件 B，先后顺序做平衡），做法和 Kestin et al. (2025) 的 AI 辅导试验一样。用留出变形题做一次延迟进行、没有辅助的测试，由不知道分组情况的助教阅卷。因为不受限制的 AI 帮助可能提高练习分数、却拉低之后的考试成绩（Bastani et al., 2025），所以延迟进行的无辅助测试才是真正算数的结果。按先备知识和语言背景分别报告结果（专长逆转效应：Kalyuga et al., 2003；考试语言：Abedi & Lord, 2001）。招募之前，先取得 IRB 批准或豁免。

## 已有的基础

- 引出这项研究的案例：在一次满分 52.5 分的静电学小测里，丢掉的 17.5 分中有 16.5 分来自往熟悉的结果公式里代入，而不是重新推导；每写对一个初始公式、每列对一步式子，阅卷人就给一分。
- 本仓库里的实现，带有单元测试，覆盖题目单元、重复题合并、讲义段落分配、公式锚点、变形题、错因和覆盖情况。
- 小模型和旗舰模型按技能运行的智能体会话：没有编造命令，能选出适合自己规模的 profile，并用 `grade` 判分（[模型实测](weak-model-test.md)）。

## 相关工作

例题与认知负荷（Sweller, 1988; Atkinson et al., 2000; Renkl & Atkinson, 2003）；子目标与迁移（Catrambone, 1998; Chi, Feltovich & Glaser, 1981）；变异理论与比较（Marton & Pang, 2006; Rittle-Johnson & Star, 2007; Rohrer, Dedrick & Stershic, 2015）；预测与自我解释（Crouch et al., 2004; Brod et al., 2018; Chi et al., 1989）；作为相反教学顺序的有效失败（Kapur, 2008; Sinha & Kapur, 2021）；测试与反馈（Roediger & Karpicke, 2006; Dunlosky et al., 2013; Hattie & Timperley, 2007）；教学一致性（Biggs, 1996; Cohen, 1987）。LLM 辅导系统及其评估：LearnLM (2024) 和 Jurenka et al. (2024)；Tutor CoPilot (Wang et al., 2024)；Bastani et al. (2025)；Kestin et al. (2025)；Pardos & Bhandari (2024)；MathDial (Macina et al., 2023)；MRBench (Maurya et al., 2025)；MathTutorBench (Macina et al., 2025)；模拟学习者（Käser & Alexandron, 2024; Jin et al., 2025）。基于资料作答（grounding）与变形题：Levonian et al. (2023)；CS50 (Liu et al., 2024)；GSM-Symbolic (Mirzadeh et al., 2025)；同构题目（Chen, 2025; Kim, Nam & Jo, 2025）。完整的参考文献见[教学方法](teaching-method.md)；其余的列在下面。

我们的定位：以往的 LLM 辅导系统，主要按对话行为（给提示、不直接透露答案）或一般的学习收益来评估。我们贡献的是：一种与具体考试的评分方式对齐的方法，一个基于学生自己文件的开放实现，以及一项针对这类考试上最关键的失败（向改一个条件的变形题迁移）的测试。

## 可能的投稿去向

Learning @ Scale、AIED 或 EDM（方法和评估）；如果真人试点在计算机课程里进行，可以投 SIGCSE 或 ITiCSE；ACL 的 BEA workshop（LLM 这一侧）；如果带评分细则的留出变形题集能成为可复用的基准（benchmark），可以投 datasets-and-benchmarks track。

## 下一步

1. 为两门公开课构建留出变形题集和评分细则。
2. 在 `eval/` 里加入条件 A 和各个消融条件的讲解生成器，复用现有的智能体测试框架（harness）。
3. 运行 RQ1 和 RQ2；用人工阅卷来验证按步骤评分器。
4. 准备试点方案和伦理审查；有合适的课程时运行 RQ3。
5. 写论文；公开变形题集、评分细则和测试框架。

## 补充参考文献

- Chen (2025). Reliable generation of isomorphic physics problems using generative AI with prompt-chaining and tool use. arXiv. https://arxiv.org/abs/2508.14755
- Cohen, S. A. (1987). Instructional alignment. *Educational Researcher*, 16(8). https://doi.org/10.3102/0013189X016008016
- Do, Sonkar & Sachan (2026). Simulating students or sycophantic problem solving? arXiv. https://arxiv.org/abs/2605.12748
- Jin, Yoo, Park, Lee, Wang & Kim (2025). TeachTune. CHI 2025. https://doi.org/10.1145/3706598.3714054
- Jurenka, I., et al. (2024). Towards responsible development of generative AI for education. arXiv. https://arxiv.org/abs/2407.12687
- Käser, T., & Alexandron, G. (2024). Simulated learners in educational technology. *IJAIED*, 34(2). https://doi.org/10.1007/s40593-023-00337-2
- Kestin, G., Miller, K., Klales, A., Milbourne, T., & Ponti, G. (2025). AI tutoring outperforms in-class active learning. *Scientific Reports*, 15. https://doi.org/10.1038/s41598-025-97652-6
- Kim, Nam & Jo (2025). Computational blueprints: Generating isomorphic math problems with large language models. EMNLP 2025 Industry. https://doi.org/10.18653/v1/2025.emnlp-industry.97
- Kortemeyer, G., Nöhl, J., & Onishchuk, D. (2024). Grading assistance for a handwritten thermodynamics exam using artificial intelligence. *Phys. Rev. PER*, 20, 020144. https://doi.org/10.1103/PhysRevPhysEducRes.20.020144
- LearnLM Team (2024). LearnLM: Improving Gemini for learning. arXiv. https://arxiv.org/abs/2412.16429
- Levonian, Z., et al. (2023). Retrieval-augmented generation to improve math question-answering. NeurIPS 2023 GAIED workshop. https://arxiv.org/abs/2310.03184
- Liu, R., Zenke, C., Liu, C., Holmes, A., Thornton, P., & Malan, D. J. (2024). Teaching CS50 with AI. SIGCSE 2024. https://doi.org/10.1145/3626252.3630938
- Macina, J., et al. (2023). MathDial. Findings of EMNLP 2023. https://doi.org/10.18653/v1/2023.findings-emnlp.372
- Macina, J., et al. (2025). MathTutorBench. EMNLP 2025. https://doi.org/10.18653/v1/2025.emnlp-main.11
- Maurya, K. K., Srivatsa, K. V. A., Petukhova, K., & Kochmar, E. (2025). Unifying AI tutor evaluation. NAACL 2025. https://doi.org/10.18653/v1/2025.naacl-long.57
- Pardos, Z. A., & Bhandari, S. (2024). ChatGPT-generated help produces learning gains equivalent to human tutor-authored help on mathematics skills. *PLOS ONE*, 19(5). https://doi.org/10.1371/journal.pone.0304013
- Renkl, A., & Atkinson, R. K. (2003). Structuring the transition from example study to problem solving. *Educational Psychologist*, 38(1). https://doi.org/10.1207/S15326985EP3801_3
- Wang, R. E., Ribeiro, A. T., Robinson, C. D., Loeb, S., & Demszky, D. (2024). Tutor CoPilot. arXiv. https://arxiv.org/abs/2410.03017
