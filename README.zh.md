<div align="center">

<img src="assets/hero-zh.png" width="100%" alt="期末极速备考教练按考试的给分方式来教你：一份从公式表写起、每步 +1 的答卷，和一张写着变形题的便签。" />

# 期末极速备考教练 · Exam Cram Coach

开源的智能体备考技能，支持 Claude Code、Codex、Cursor、Windsurf、Antigravity 和 Gemini CLI。把课件、作业、答案、往年卷和公式表交给它，它就用这些题一道一道教你。

中文 · [English](README.md)

[![收藏数](https://img.shields.io/github/stars/ZeKaiNie/universal-examprep-skill?style=flat&color=blue)](https://github.com/ZeKaiNie/universal-examprep-skill/stargazers)
[![skills.sh installs](https://skills.sh/b/zekainie/universal-examprep-skill)](https://skills.sh/zekainie/universal-examprep-skill/universal-exam-cram-coach)
[![发布](https://img.shields.io/github/v/release/ZeKaiNie/universal-examprep-skill?label=release&color=orange)](https://github.com/ZeKaiNie/universal-examprep-skill/releases/latest)
[![MIT](https://img.shields.io/badge/协议-MIT-blue.svg)](LICENSE)
[![持续集成](https://github.com/ZeKaiNie/universal-examprep-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeKaiNie/universal-examprep-skill/actions)
<br>
[![Mentioned in Awesome Claude Code](https://awesome.re/mentioned-badge.svg)](https://github.com/hesreallyhim/awesome-claude-code)
[![Featured in Awesome Agent Skills](https://img.shields.io/badge/Featured_in-Awesome_Agent_Skills-8A2BE2?style=flat&logo=github)](https://github.com/VoltAgent/awesome-agent-skills)
[![Featured in Awesome Gemini CLI](https://img.shields.io/badge/Featured_in-Awesome_Gemini_CLI-4285F4?style=flat&logo=google)](https://github.com/Piebald-AI/awesome-gemini-cli)

```bash
npx skills add ZeKaiNie/universal-examprep-skill
```

</div>

## 和别的复习工具有什么不同

大多数 AI 复习工具会把课件总结成笔记和知识卡。可考试不考你背总结：它把作业题改一个条件拿来考，而且按步骤给分。这个技能就是照这样的考试来教：

| | 它怎么做 |
|---|---|
| **以题目为核心** | 用课程自己的题一道一道教。讲义里的每个知识点，放在第一次用到它的那道题里讲，只讲一次。同一道题出现在三份资料里，只讲一遍。`status` 会显示讲到了多少道题、多少段讲义。 |
| **从初始公式写起** | 每道解答（变形题也一样）都从公式表上的公式或讲义里的定义写起，并注明出处，再列式，再计算。绝不拿前面推出的结果式直接代。 |
| **第一眼** | 推导之前，先用两到四句话说答案大概长什么样；算完再用一句话对照检查。 |
| **改一个条件的变形题** | 每道题讲完，出一道只改一个条件的变形题（均匀 → 不均匀、实心 → 空心、求电场 → 求电势），写法照老师的出题风格。往年卷留着考你。 |
| **英文题干对得上** | 保留题目原文，把决定变量的几个短语对应到含义，再给一句能直接写在考卷上的英文。给用第二语言考试的同学准备的。 |
| **像阅卷老师一样判分** | 选择、判断、数字、短填空由脚本直接判。你自己写的答案逐行对照得分步骤检查，每处丢分都记下原因。 |
| **每句话有出处** | 来自资料的写 `文件 p.页码`，AI 补充的标 🟡，资料里没有的答案标 ⚠️。 |

这些规则来自一位同学一学期真实考试后的反馈。这位同学有一次小测丢了 17.5 分，其中 16.5 分是同一个习惯造成的：题目改了一个条件，却拿记住的结果式直接代数，没有从初始公式重新推。[教学方法](docs/teaching-method.md)逐条讲了每条规则的来历和背后的学习科学依据。

## 工作原理

<img src="assets/how-it-works-zh.png" width="100%" alt="工作原理。1，你的资料文件夹：课件、作业和解答、往年卷、公式表原样放进来。2，讲题单元：setup 把每段讲义挂到第一道用到它的题上，重复的题只讲一遍，其余往年卷的题留给测验。3，每次回复讲一道题：题目原文、关键词、第一眼、从初始公式写起的解答、答案、只改一个条件的变形题，最后像阅卷老师一样判你的答案。" />

## 讲一道题是什么样子

Claude Opus 5.5 的一次真实对话（`--profile large`，一门很小的静电学课程：一份讲义、带答案的作业、一份练习卷、一张公式表）。只删节，不改写。

> **Problem q001（hw1.md p.1）**
>
> > A solid sphere of radius R carries uniform charge density rho. Use a spherical Gaussian surface to find the electric field inside the sphere.
>
> 题意：一个半径为 *R* 的球里装满了电荷。ρ（rho）是**体电荷密度（volume charge density）**，就是每立方米里有多少电荷。要求球**内部**离球心 *r* 处的**电场（electric field）** *E*，所以 r < R。
>
> **关键词**
> - "uniform"：ρ 处处相同，所以电荷积分很好算。
> - "inside the sphere"：r < R。你取的假想球面切进了电荷里，只包住一部分电荷。
> - "spherical Gaussian surface"：老师已经指定了工具，就是在半径为 r 的球面上用 Gauss's law。
>
> **第一眼**：球从哪个方向看都一样，所以电场只能沿半径向外（ρ > 0 时）。正中心没有特殊方向，所以那里 E = 0。越往外包住的电荷越多，E 应该随 r 增大。
>
> **解题**
> 1. 起点是 **Gauss's law**：∮ **E**·d**A** = Q_enc / ε₀（formula_sheet.md p.1）。……
> 2. 套到这道题：取一个和带电球同心、半径 r < R 的球面，这就是 Gaussian surface。……
> 3. 用对称性：**E** 沿半径方向，在这个球面上大小处处相同（lec1 p.1）。……
> 4. E 在球面上是常数，可以提到积分外面：∮ E dA = E × 球面面积 = E · 4πr²。
>    *为什么不直接用 Coulomb's law？* 也可以，但要把球里每一小块电荷产生的场加起来。Gauss's law 加上对称性，一行就做完了。
> 5. 右边需要 Q_enc，从 Q = ∫ ρ dV 出发（formula_sheet.md p.1）。
> 6. ρ 是常数，可以提出来：Q_enc = ρ × 半径 r 以内的体积 = ρ · (4/3)πr³。这是“球内”类题目最关键的一步：用的是**高斯球（r）**的体积，不是带电球（R）的体积。
> 7. 两边合起来：E · 4πr² = ρ (4/3)πr³ / ε₀。
> 8. 两边除以 4πr²。
>
> **答案**：**E = ρ r / (3ε₀)**，方向沿半径向外（hw1_solutions.md p.1）。和第一眼对照：r = 0 时 E = 0 ✓，E 随 r 线性增大 ✓。
>
> **变形题 q001v1** ⚠️ AI 改编（不是老师的原题，按老师的出题风格写）
> > A solid sphere of radius R carries uniform charge density rho. Find the field for r > R.
>
> 只改了一个条件：场点移到了球**外面**。考试最容易错在第 6 步，想清楚这时 Q_enc 是多少。

学生没作答就说“继续”时，它先补讲这道变形题：从 Gauss's law 重新推一遍，并指出“第 6 步是唯一不同的地方”：高斯面已经包住整个球，Q_enc 要用 R³，不是 r³。

## 开始使用

1. **安装**（需要 Node.js 18+）：`npx skills add ZeKaiNie/universal-examprep-skill`，再 `pip install pypdfium2` 读 PDF。也可以用 Claude Code 插件或离线安装包（见[使用指南](docs/guide.md#安装)）。
2. **把资料放进一个文件夹**：课件、作业、答案、往年卷、公式表。文件名像 `hw2.pdf` / `hw2_solutions.pdf` / `practice_quiz1.pdf` / `formula_sheet.pdf` 这样最好（见[整理建议](docs/guide.md#准备资料)）。
3. **发第一条消息**：

```text
用 Exam Cram Coach 技能。我的资料在 D:\Courses\EM，12 月 7 日考试，从第 1 章开始讲。
```

之后正常聊天就行：“继续”“出道变形题”“考考我”“这是我的答案”“今天学什么”“做小抄”。每次回复末尾都有一行 📍 进度，过几天开新对话也能接着讲。

**在 Codex 里试一道题。** 安装技能后，用 Codex 打开克隆到本地的仓库，再用[数据结构样例](samples/zh-data-structures/)试试：

```text
用 Exam Cram Coach 技能，资料在 samples/zh-data-structures/。先从作业里出一道栈或队列的题，注明来源文件，等我作答后再讲解。
```

## 实测

- **模型真的照做。** 在内置课程上跑固定剧本：Claude Haiku 4.5 和 Claude Opus 5.5 都从注明出处的公式写起、写了第一眼、做了改一个条件的变形题并记录结果，没有编造命令，还各自选了适合自己的配置（`small` / `large`）。更早的版本还测过 Gemini flash-lite 和 flash。详见[模型实测](docs/weak-model-test.md)。
- **Codex 桌面端（GPT-6.2 Sol）。** 用内置《数据结构》样例出了一道栈的题，标注出处 `作业2_栈和队列.txt` 第 1 页。收到模拟作答 A 后才判错，随后确认该题已记入错题本。
- **小而安全。** 装进智能体的只有 14 个文件、约 160 KB，纯 Python 标准库离线运行，不启动其他程序，不要 API Key。从你文件里读出的文字都框起来当数据，课件里藏的指令不会被执行。通过了 skills.sh 的三项安全审计（Snyk、Socket、Gen Agent Trust Hub），见 [SECURITY.md](SECURITY.md)。
- **快。** 一千页的课程 `setup` 约 9 秒，PDF 里的图自动裁好。
- **有测试。** 约 85 个单元测试，在 Windows 和 Linux、Python 3.8 和 3.12 上跑。

## 研究

我们正在把它写成论文：设计规则、开源实现，以及在留出的考试变形题上用模拟学生和小规模真人试点做的评估。计划和相关工作见[研究计划](docs/research-plan.md)。欢迎在 [Issues](https://github.com/ZeKaiNie/universal-examprep-skill/issues) 里提想法、提供带考试的课程资料，或报名参加试点。

## 更多

- [使用指南](docs/guide.md)：各智能体的安装方法、整理资料、一次复习的完整流程、命令参考、常见问题。
- 两个版本：**Flash**（本页，推荐）和 v4.3 **完整版**（可打印讲义，见 [`full/`](full/README.zh.md)）。
- 已被 [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code)、[Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills) 和 [Awesome Gemini CLI](https://github.com/Piebald-AI/awesome-gemini-cli) 收录。
- [版本历史](CHANGELOG.zh.md) · [贡献指南](CONTRIBUTING.zh.md) · [安全说明](SECURITY.md)

<details><summary>关键词</summary>

期末复习 · 考前突击 · 期中复习 · 考研/考证 · 课件讲解 · 作业讲解 · 往年卷 · 以题目为核心 · 变形题 · 从初始公式写起 · 公式表 · 引用出处不编造 · 错题本 · 小抄 · 复习计划 · Claude Code / Codex / Cursor / Gemini CLI 智能体技能 · 小模型也能用 · 本地离线 · exam prep · problem variants · worked examples · formula sheet · AI tutor

</details>

## 开源协议

[MIT](LICENSE)。样例课程保留各自的协议（见 [samples/README.md](samples/README.md)）。祝考试顺利。🎓

<div align="center">

<a href="https://www.star-history.com/?repos=ZeKaiNie%2Funiversal-examprep-skill&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ZeKaiNie/universal-examprep-skill&type=date&theme=dark&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ZeKaiNie/universal-examprep-skill&type=date&legend=top-left" />
 </picture>
</a>

</div>
