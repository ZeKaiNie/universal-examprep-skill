# 期末极速备考教练 6 背后的教学方法

[English](teaching-method.en.md) · 中文

第 6 版围绕一个想法来设计：**考试怎么评分，就怎么教。** 下面这些规则不是坐在桌前想出来的。它们来自一位同学一个学期的反馈：那个学期有四门工科课程（电磁学、操作系统、概率、电路）的真实考试，同时还在准备技术面试。每当一份复习讲义没帮上忙，这位同学都会说出原因；这些原因反复出现，就成了规则。每条规则都写明了它从哪里来、技能为此做了什么，以及与之相符的学习科学研究。

## 起因

这位同学原来用 AI 写的复习讲义备考。这些讲义按课件一页一页地讲，还配有“知识卡”、总结和术语表。考试是过了，但讲义要花好几个小时看，而且题目一变就应付不了。一次小测之后的评价是：

> “目前的还是太复杂了，并且我发现教程内部还是存在很多重复的内容，推导过程也并不干净利落，应该确保详细通俗的同时去掉那些无用的知识卡之类的，一切以题目为核心进行讲解，以节省复习时间和思考成本，同时确保题目的确覆盖，并且在题目内解释了所有讲座内的知识点。”

批改过的小测发回来以后，丢分的原因非常明确。在一次满分 52.5 分的静电学小测里，这位同学丢了 17.5 分，其中 16.5 分来自同一个习惯：遇到改了一个条件的题（比如电荷密度不均匀，或者把实心球换成空心球），直接拿熟悉情形的结果公式往里代，而不是从通用公式重新推起。每写对一个初始公式、每列对一步式子，阅卷人就给一分，所以走错一条捷径，几乎就丢掉了全部分数：

> “很多题目你并没有给出一个初始的公式，而是直接给出了结果算式，你对我说过的精简过程的理解有错误，导致我面对变形题时的应对能力变弱，无法根据初始公式进行一步一步的推导。”

## 规则

### 1. 以题目为先

**来源。** “一切以题目为核心进行讲解……并且在题目内解释了所有讲座内的知识点”。在一门操作系统课上，这位同学又补充：“我不要什么先在前面给题目，答案全排在后面这种类似的安排，我要能按人类的注意力顺利读下去的版本，而不是跳跃性的讲解”。

**技能怎么做。** `setup` 把每一章变成若干教学单元：每个单元是课程里的一道题，按顺序排。每一段讲义都挂到*最早*用到它的那道题上（判断依据是讲义段落与“题目文字加参考答案”之间按 idf 加权的词语重合度），所以每个知识点只讲一次，而且就在需要它的那一步讲。同一道题如果同时出现在课堂资料、作业和模拟卷里，会合并成一道，只解一次，并列出所有出处。没有题目用到的讲义放在最后，简短地读一遍。`status` 会报告覆盖情况：讲过的题目占全部题目的多少，讲过的讲义段落占全部段落的多少。

**研究依据。** 对初学者来说，学习例题（worked examples）比没有指导地自己摸索解题效果更好，因为它节省工作记忆（Sweller, 1988; Atkinson et al., 2000）。在用到概念的地方讲概念，就是同一批文献里的整合格式（integrated format）思想。

### 2. 从初始公式写起

**来源。** 上面那次小测，以及随后的纠正：简洁的解答可以省掉算术，但绝不能省掉初始公式或列式。

**技能怎么做。** 每道解答都从初始公式开始（公式表上的那一行，或讲义里的定义，并注明出处），接着写出针对这道题的列式，然后一步一行，每一步给一个理由。如果资料里有一个文件名像公式表的文件，`setup` 会抽出其中的公式行，每个单元会打印它最可能用作起点的三行。变形题也遵守同样的规则。`tag` 会记录像“直接代入结果公式”这样的错因，`status` 会显示反复出现的错因。

**研究依据。** 把子目标（subgoal）写清楚的例题，更容易迁移到新题上（Catrambone, 1998）。初学者按表面特征给题目分类，专家按原理分类（Chi, Feltovich & Glaser, 1981）；每次都从原理出发，就是在训练专家的习惯。按步骤给分正是这套方法必须对上的评价方式（Biggs, 1996）。

### 3. 第一眼

**来源。** “很多时候你讲题目的时候得说一些直觉，比如我错的那些，什么圆球，什么导体中心的电子，什么无限大的带电平台，我看到他们第一眼得有一个大概的思路，他们的电场和势能大概是什么样的。”

**技能怎么做。** 推导之前，家教先写两到四句话（有几何结构时再配一张草图），说明答案大致是什么样子：方向如何、在哪里为零、怎样增大或减小、在近处和远处像什么。得出答案后，再用一行话拿它和第一眼的判断对照。

**研究依据。** 先预测、再看结果，能加深理解（Crouch et al., 2004），主要是因为预测落空时的意外感（Brod, Hasselhorn & Bunge, 2018）。对每一步做自我解释（self-explanation），是从例题中学到东西的机制（Chi et al., 1989）。

### 4. 按老师的风格出改一个条件的变形题

**来源。** 来自对那次小测的分析：真正的考题就是练习题改掉一个条件，比如把均匀密度改成不均匀，把实心改成空心，把圆柱改成球，把求电场改成求电势。后来这位同学又说：“可以不要那么长，除非是必要的，题目能解释的东西就没必要浪费口舌在讲解上了，还不如多出几道变形题，比如这次期中出的第一道题目我在之前的类似题目中就不熟悉”。还说过：“教授的题目一般写的很长很难读，如果你要写题目就得使用类似风格，不然我到考场上根本不知道怎么做”。

**技能怎么做。** 每道题讲完后，📍 行会提示运行 `variant <id>`。它会打印原题、原题的参考答案、一道这位老师出的题作为风格样板，以及可以改动的几类条件（已知量、形状或结构、要求的量、位置或边界、与别的题组合）。家教只改一个条件，先自己从初始公式把答案算出来（但不把解答给学生看），再出题，标上 ⚠️ AI 改编，并记录学生的结果。往年考题不放进教学单元（除非这一章没有别的题），这样测验时就能用学生没见过解法的题来考。

**研究依据。** 只有当一个特征在变化、其他一切保持不变时，学习者才会注意到这个特征（Marton & Pang, 2006; Marton, 2015）。把几种解法并排比较能促进迁移（Rittle-Johnson & Star, 2007）；把不同题型混在一起练，学生就得自己判断该用哪种方法（Rohrer, Dedrick & Stershic, 2015）。大语言模型（LLM）自己也会在改了条件的题目上出错，哪怕原题它们会做（Mirzadeh et al., 2025）；所以家教必须把每道变形题重新推一遍，而不是把原来的答案改一改。

### 5. 考试语言的桥梁

**来源。** “必要时双语，因为我要能看懂quiz题目”；“题目要有英文，不然到考场上我都不认识”。在一门面试课上还有一条：每一节最后给出学生能说出口的英文，再加一行中文意思。

**技能怎么做。** 题目按原文展示。挑出两到五个决定变量、方向、极限或问题要求的短语，说明它们的意思，而不是把整道题都翻译出来。术语第一次出现时，给出它在考试语言里的名字。题目要求解释或论证时，家教给出一两句可以原样写到考卷上的话。

**研究依据。** 考题使用的语言，会影响用第二语言答题的学生的分数（Abedi & Lord, 2001）。这个技能保留原文的语言，再搭一座桥，而不是把题目改简单。

### 6. 像阅卷人一样判分

**来源。** 在操作系统课上，这位同学说过：一节课如果既不给出确切的得分点，也不拿自己的代码来对比，学起来就没有明确的方向。于是要求把评分细则（rubric）的条目放在代码旁边，并逐行标注自己的答案。

**技能怎么做。** `grade` 自己给选择、判断、数字和短填空题判分并记录；其他题交回给家教，并附上参考答案。学生拿出自己写的解答时，家教按得分步骤（初始公式、列式、积分限或所包围的量、结果、单位）逐行核对，记录下来，并用 `tag` 写明错因。反复出现的错因会显示在 `status` 里，也会列在小抄的最上面。

**研究依据。** 做练习测试比重读效果好（Roediger & Karpicke, 2006; Dunlosky et al., 2013）。反馈最有效的时候，是它能说清当前的作答离目标还差多少、下一步该做什么（Hattie & Timperley, 2007）。

### 7. 按人的阅读顺序写，不说废话

**来源。** 类似的纠正有很多次：“codex的废话太多，能记住的要点却很少”；“很奇怪，我不知道你在写什么”（说的是用箭头和缩写串起来的笔记）；“对题目没有解释，莫名其妙就开始讲”；“最基础的要求是尽可能对图解释”。还经常冒出初学者自然会问的问题（“所以呢？”），这些本该在正文里就讲清楚。

**技能怎么做。** 每次回复只讲一道题，顺序固定，不加小标题，依次是：题目、已知什么和求什么、关键短语、第一眼、解答、答案和核对、考场上能写的句子。句子简短、完整、平实；没有知识卡、总结、术语表或自测框；不重复题目里已经说过的话；每张图都在用到它的地方讲（它是什么、看哪里、记住哪一句）。

**研究依据。** 在各种学习技巧里，写总结属于最没用的一类（Dunlosky et al., 2013）。把文字和它要解释的图放在一起，能减少注意力分散（split attention）（Atkinson et al., 2000）。

### 8. 每个事实都标出处

这一条沿用早期版本：来自文件的每个事实都带 `file p.N`，家教自己补充的内容标 🟡，资料里没有的答案标 ⚠️。没有依据的 AI 帮助可能提高练习分数，却拉低之后的考试成绩；而拿到老师解答的 AI 家教避免了这种伤害（Bastani et al., 2025）。

## 规则刻意不包括的内容

知识卡、章节总结、术语表、记忆口诀、“要点回顾”、每道题都套用的一套固定小标题、完整的逐句对照翻译，以及学生没要求的作业。这些东西在早先的讲义里都试过，学生说它们花时间又没帮助之后，就都删掉了。

## 局限

这些规则来自一个学生，所以它们描述的是：一个用第二语言准备按步骤给分的 STEM 考试的初学者，什么做法对他有效。水平较高的学生可能不需要完整的推导（即专长逆转效应，expertise-reversal effect；Kalyuga et al., 2003），也有研究主张在任何讲解之前先让学生尝试解题（Kapur, 2008; Sinha & Kapur, 2021）。变形题由 AI 编写，可能出错；技能会给它们加上标记，并要求家教先自己解一遍。这套方法对其他学生是否有帮助，正是[研究计划](research-plan.md)要回答的问题。

## 参考文献

- Abedi, J., & Lord, C. (2001). The language factor in mathematics tests. *Applied Measurement in Education*, 14(3). https://doi.org/10.1207/S15324818AME1403_2
- Atkinson, R. K., Derry, S. J., Renkl, A., & Wortham, D. (2000). Learning from examples: Instructional principles from the worked examples research. *Review of Educational Research*, 70(2). https://doi.org/10.3102/00346543070002181
- Bastani, H., Bastani, O., Sungu, A., Ge, H., Kabakcı, Ö., & Mariman, R. (2025). Generative AI without guardrails can harm learning. *PNAS*, 122(26). https://doi.org/10.1073/pnas.2422633122
- Biggs, J. (1996). Enhancing teaching through constructive alignment. *Higher Education*, 32(3). https://doi.org/10.1007/BF00138871
- Brod, G., Hasselhorn, M., & Bunge, S. A. (2018). When generating a prediction boosts learning: The element of surprise. *Learning and Instruction*, 55. https://doi.org/10.1016/j.learninstruc.2018.01.013
- Catrambone, R. (1998). The subgoal learning model. *Journal of Experimental Psychology: General*, 127(4). https://doi.org/10.1037/0096-3445.127.4.355
- Chi, M. T. H., Bassok, M., Lewis, M. W., Reimann, P., & Glaser, R. (1989). Self-explanations. *Cognitive Science*, 13(2). https://doi.org/10.1207/s15516709cog1302_1
- Chi, M. T. H., Feltovich, P. J., & Glaser, R. (1981). Categorization and representation of physics problems by experts and novices. *Cognitive Science*, 5(2). https://doi.org/10.1207/s15516709cog0502_2
- Crouch, C. H., Fagen, A. P., Callan, J. P., & Mazur, E. (2004). Classroom demonstrations: Learning tools or entertainment? *American Journal of Physics*, 72(6). https://doi.org/10.1119/1.1707018
- Dunlosky, J., Rawson, K. A., Marsh, E. J., Nathan, M. J., & Willingham, D. T. (2013). Improving students' learning with effective learning techniques. *Psychological Science in the Public Interest*, 14(1). https://doi.org/10.1177/1529100612453266
- Hattie, J., & Timperley, H. (2007). The power of feedback. *Review of Educational Research*, 77(1). https://doi.org/10.3102/003465430298487
- Kalyuga, S., Ayres, P., Chandler, P., & Sweller, J. (2003). The expertise reversal effect. *Educational Psychologist*, 38(1). https://doi.org/10.1207/S15326985EP3801_4
- Kapur, M. (2008). Productive failure. *Cognition and Instruction*, 26(3). https://doi.org/10.1080/07370000802212669
- Marton, F. (2015). *Necessary Conditions of Learning*. Routledge.
- Marton, F., & Pang, M. F. (2006). On some necessary conditions of learning. *Journal of the Learning Sciences*, 15(2). https://doi.org/10.1207/s15327809jls1502_2
- Mirzadeh, I., et al. (2025). GSM-Symbolic. ICLR 2025. https://arxiv.org/abs/2410.05229
- Rittle-Johnson, B., & Star, J. R. (2007). Does comparing solution methods facilitate conceptual and procedural knowledge? *Journal of Educational Psychology*, 99(3). https://doi.org/10.1037/0022-0663.99.3.561
- Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning. *Psychological Science*, 17(3). https://doi.org/10.1111/j.1467-9280.2006.01693.x
- Rohrer, D., Dedrick, R. F., & Stershic, S. (2015). Interleaved practice improves mathematics learning. *Journal of Educational Psychology*, 107(3). https://doi.org/10.1037/edu0000001
- Sinha, T., & Kapur, M. (2021). When problem solving followed by instruction works. *Review of Educational Research*, 91(5). https://doi.org/10.3102/00346543211019105
- Sweller, J. (1988). Cognitive load during problem solving. *Cognitive Science*, 12(2). https://doi.org/10.1207/s15516709cog1202_4
