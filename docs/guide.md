# 期末极速备考教练 · 使用指南

[English](guide.en.md) · 中文

[首页](../README.zh.md)上没写的内容都在这里：给各个智能体安装、准备资料、一次复习中每条命令做了什么、工具会写出哪些文件、命令参考、两个版本，以及常见问题。

## 目录

1. [安装](#安装)
2. [准备资料](#准备资料)
3. [一次复习的每一步](#一次复习的每一步)
4. [`exam-cram/` 文件夹里会有什么](#exam-cram-文件夹里会有什么)
5. [命令参考](#命令参考)
6. [两个版本](#两个版本)
7. [常见问题](#常见问题)
8. [给开发者](#给开发者)

## 安装

**你需要：** 一个能运行终端命令、能读文件的编程智能体（Claude Code、Codex、Cursor、Windsurf、Antigravity、Gemini CLI、GitHub Copilot，以及另外 40 多种），Python 3.8 或更新版本；另外可以选装 `pip install pypdfium2`，用来读 PDF 文本和裁图。课程以 PDF 为主时，尽量用智能体的桌面版或 IDE 版，因为终端显示不了图。

**一条命令**（`npx` 需要 Node.js 18 或更新版本）：

```bash
npx skills add ZeKaiNie/universal-examprep-skill
pip install pypdfium2
```

它会问你给哪些智能体安装，以及装在当前项目还是装给你的用户账号（`-g`）。它只复制一个文件夹 `universal-exam-cram-coach/`：14 个文件，约 160 KB；里面的工具离线运行。以后用 `npx skills update` 更新。

**Claude Code 插件**（不需要 Node.js）：

```text
/plugin marketplace add ZeKaiNie/universal-examprep-skill
/plugin install universal-exam-cram-coach@exam-cram-coach
```

**让智能体替你装：**

```text
Install the Exam Cram Coach skill for this agent: run `npx skills add ZeKaiNie/universal-examprep-skill --skill universal-exam-cram-coach`, then `pip install pypdfium2`, then `python <installed folder>/coach.py doctor` and show me its output.
```

**离线安装，用发布包。** 从[最新发布](https://github.com/ZeKaiNie/universal-examprep-skill/releases/latest)下载 `universal-exam-cram-coach-flash.zip` 和 `SHA256SUMS.txt`，先核对哈希值（`sha256sum -c SHA256SUMS.txt`；macOS 用 `shasum -a 256 -c SHA256SUMS.txt`；Windows 用 `certutil -hashfile universal-exam-cram-coach-flash.zip SHA256`），再解压到智能体的技能目录：

| 智能体 | 用户级技能目录 |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |
| Cursor | `~/.cursor/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` |
| Antigravity | `~/.gemini/antigravity/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |

解压后应该得到 `…/skills/universal-exam-cram-coach/SKILL.md`。用 `python ~/.claude/skills/universal-exam-cram-coach/coach.py doctor` 检查安装是否成功（路径换成你的智能体的目录）。

**升级。** 5.0 和 5.1 版以 `exam-cram-coach` 的名字安装，并且会复制整个仓库：先运行 `npx skills remove exam-cram-coach`（装在用户级的加 `-g`），再重新安装。学习工作区是分开存放的，进度不会丢；升级到 6.0 之后，对资料文件夹再运行一次 `setup`，让它生成题目单元（进度会保留）。v4.3 完整版用 `--skill universal-exam-cram-coach-full` 安装（[怎么更新它](../full/README.zh.md)）。

## 准备资料

把所有东西放进一个文件夹（有子文件夹也可以）：幻灯片、讲义、作业、答案、小测、往年试卷、公式表。养成下面几个习惯，自动匹配就能做到完全准确：

| 目标 | 做法 |
|---|---|
| 章节顺序正确 | 讲义文件名里带编号：`lec3.pdf`、`Lecture 03 - Sorting.pptx`、`第3章_栈.pptx`。一个大文件里有“Chapter N”这样的标题时，会按这些标题拆开。 |
| 作业和答案配对 | 主文件名相同：`hw2.pdf` + `hw2solutions.pdf`、`作业2.txt` + `作业2答案.txt`。像 `hw2 (4)(1).pdf` 这样的下载后缀会被忽略。 |
| 题目能被识别 | 题目要编号：`Problem 3`、`3.`、`(3)`、`第3题`，或教材题号 `Problem 1.3.10`。遇到“二、填空题”，编号会重新开始。 |
| 往年考题留给测验 | 文件名里带 `exam`、`quiz`、`midterm`、`final`、`试卷`、`真题` 或 `期末`。作业会一道一道拿来讲；往年考题留着考你，除非某一章没有别的题。 |
| 初始公式 | 把公式表命名为 `formula_sheet.pdf`（或 `公式表`、`equation sheet`、`crib sheet`）。这样每道题都会列出它最可能从公式表上哪几行开始。 |
| 同一道题出现在几个文件里 | 什么都不用做：重复的题会合并，其他出处列在“同一道题也出现在”下面；如果往年考试考过它，也会注明。 |
| 图 | PDF、PPTX 和 DOCX 都不用管。散装图片命名为 `fig3.png`，会归到第 3 章。 |
| 扫描件和手写 | 会被识别出来并跳过，绝不会当作题目或答案。 |

支持的格式：`.pdf`（需要 `pypdfium2` 或 `pypdf`）、`.pptx`、`.docx`、`.md`、`.txt`、`.html` 和图片。

## 一次复习的每一步

| 你说 | 智能体运行 | 你得到 |
|---|---|---|
| 第一句话，带上资料文件夹和考试日期 | `setup <folder> --date …` | 章节清单、找到的题目、合并掉的重复题、有多少段讲义会放进题目里讲，以及提醒 |
| “继续” | `next` | 一道题：原文题面和配图、关键短语、第一眼判断、从初始公式开始的解答（这道题需要的讲义知识点在用到的那一步讲），以及对照第一眼判断核对过的答案 |
| 再说一次“继续” | `variant <id>` | 同一道题改掉一个条件，按你老师的出题风格写，标 ⚠️ AI 改编；你的答案会被核对并记录 |
| “考考我” | `quiz`，然后 `grade <id> "…"` | 一道往年考题或作业题；简短的答案由脚本判分 |
| 你自己答案的照片或文字 | `answer`、`tag` | 对照得分步骤逐行检查，并指出丢分的原因 |
| “今天该学什么？” | `plan` | 把剩下的章节分到考试前的每一天，并列出每章的题目和往年考题 |
| “做小抄” | `cheatsheet` | `cheatsheet.md`：你的总结、疑难点、错题、反复出现的错因，以及题目索引 |
| 几天后开新对话 | `status` | 上次停在哪里、覆盖情况、反复犯的错 |

每次回复最后都有一行从工具照抄的 📍 进度（章节和步数、测验得分、错题、剩余天数、下一条命令），所以不管会话多长，还是换了新对话，都不会丢掉进度。

## `exam-cram/` 文件夹里会有什么

| 路径 | 是什么 |
|---|---|
| `study_state.json` | 唯一的状态文件：课程、考试日期、profile、进度、测验结果、错题、变形题、错因、笔记 |
| `progress.md`、`notebook.md` | 状态的可读视图 |
| `quiz_bank.json` | 每一道题，以及它的答案、出处、所属章节、配图和它还出现在哪些文件里 |
| `units.json` | 讲课顺序：每章的题目、每道题要讲的讲义段落，以及没有题目用到的段落 |
| `formulas.json` | 在公式表上找到的公式行 |
| `chapters/chNN_title.md` | 带 `[file p.N]` 锚点的章节全文 |
| `figures/` + `figures.json` | 裁好的图 |
| `index.json` | `ask` 用的检索块 |
| `cheatsheet.md` | 由 `cheatsheet` 写出 |

想从头来过，删掉这个文件夹，或者运行 `setup … --fresh`。

## 命令参考

```text
python coach.py setup <folder> [--date YYYY-MM-DD | --days N] [--profile small|standard|large] [--lang zh|en] [--name COURSE] [--start N] [--slice CHARS] [--fresh]
python coach.py status                        进度、覆盖情况、反复犯的错
python coach.py next [--repeat|--back]        下一个题目单元（或没有题目用到的讲义）
python coach.py variant <id> [--text "…"]     搭出一道改一个条件的变形题框架；打印变形题题号
python coach.py quiz [-n N] [--chapter N] [--all]        先出待复习的错题，再出往年考题
python coach.py grade <id> "answer"           给选择 / 判断 / 数字 / 短填空判分并记录
python coach.py check <id>                    参考答案、出处和答案图
python coach.py answer <id> right|wrong|skip [--note …] [--tag "cause"]   记录作答结果（也可以用变形题题号）
python coach.py tag <id> "cause"              记录答案丢分的原因
python coach.py ask "keywords" [-k 5] [--chapter N]      在资料里检索（退出码 4 = 没找到）
python coach.py page <file> <page>            打印讲义某一页的文字和这一页的图
python coach.py chapter N [--part K]          一段一段地读一章
python coach.py goto N [--restart]            切换章节
python coach.py done [--chapter N]            结束本章
python coach.py note "…" [--type summary|confusion|note] [--chapter N]
python coach.py mistakes [--answers]          待复习的错题，包括变形题
python coach.py cheatsheet [--out FILE]       生成小抄
python coach.py plan [--date D | --days N]    到考试日期为止的逐日计划
python coach.py export [--to DIR] [--qid …] [--chapter N] [paths…]   把图复制到聊天界面能显示的地方
python coach.py figures [--chapter N] [--file F] [--page P]
python coach.py figure <file> <page> [--crop x0,y0,x1,y1] [--scale 2]
python coach.py doctor | help
```

`--workspace PATH`（或 `EXAM_CRAM_WORKSPACE`）用来指定工作区；不指定就用上一次的。`--profile small` 让每道题附带的讲义更短，每次测验只出一道题（适合小模型或快速模型）；`--profile large` 附带更多讲义，每次出五道题（适合旗舰模型）；由智能体自己选。

## 两个版本

| | **Flash 版**（`skills/universal-exam-cram-coach/`，推荐） | **完整版**（v4.3，[`full/`](../full/)） |
|---|---|---|
| 适合谁 | 所有快要考试的人；小模型或本地模型 | 想要完整建知识库、可打印的 HTML/PDF 复习讲义和核验流水线的人 |
| 准备 | 一条命令，几秒 | 几步确认；智能体自己渲染页面 |
| 智能体要读的技能文本 | 约 12 KB | 约 140 KB |
| 讲课顺序 | 一道题一道题讲 | 一章一章讲 |
| 小模型能用 | 能（实测 Gemini flash-lite、Claude Haiku） | 不能 |

两个版本不共用工作区：切换之后，要重新运行 `setup`。

## 常见问题

**智能体说 PDF 需要 pypdfium2。** 运行 `pip install pypdfium2`（Windows 上用 `py -m pip install pypdfium2`），然后让它重新运行 `setup`。

**我看不到图。** 终端显示不了图片，请用智能体的桌面版或 IDE 版。基于 VS Code / Electron 的聊天面板（Cursor、Windsurf、Antigravity）会拦截当前打开的工作区以外的图片；这时技能会用 `coach.py export` 把图复制过来，再嵌入复制后的文件。

**我的幻灯片是扫描件。** 它们会被列为“没有文字”；智能体可以用 `coach.py figure <file> <page>` 渲染任意一页，再用自己的视觉能力去读。

**一道题只显示“Problem 1.4.4”。** 题干在教材里，不在你的文件夹里。工具会打印参考解答开头给出的已知条件（🟡），智能体照着解答来讲；它不能自己编一个题干。

**一道题也没找到。** 题目所在行的开头要有编号或题号（见上文）。没有题目时，各章会像以前一样当作阅读材料，一段一段地讲。

**变形题是对的吗？** 变形题由智能体编写，标有 ⚠️，而且智能体必须先从初始公式把每道变形题解一遍，才能拿给你。把变形题当成同学出的练习题：有用，但不算权威。

**有好几门课。** 每个资料文件夹都有自己的 `exam-cram/`；同时开几个对话时，各自传 `--workspace`。

**我的数据会传到哪里？** 哪里都不传。工具只往 `exam-cram/` 里写文件；你的智能体宿主能看到工具打印的内容，就像你用它打开任何文件一样。

**安全吗？课程文件里如果有写给 AI 的指令怎么办？** 安装进去的技能只有 14 个小文件，不联网、不启动子进程、不含任何密钥。从你的文件里打印出来的所有内容都夹在 `<<<MATERIAL` 和 `MATERIAL>>>` 之间，`SKILL.md` 要求智能体只把这些内容当作课程内容。详见 [SECURITY.md](../SECURITY.md)。

**没有智能体，或者没有 Python，能用吗？** 每条命令都输出纯文本，所以 `next` 和 `quiz` 单独就能用。没有 Python 时，技能会让智能体自己读文件，并遵守同样的规则。

## 给开发者

```bash
git clone https://github.com/ZeKaiNie/universal-examprep-skill
cd universal-examprep-skill
pip install pypdfium2
python -m unittest discover -s tests              # 约 85 个测试，几秒钟
python coach.py setup samples/zh-data-structures  # 内置的中文样例课
python samples/fetch.py                           # MIT 6.006 + 耶鲁 PSYC 110（CC BY-NC-SA）
python eval/agent_smoke.py claude --model claude-haiku-4-5-20251001 --materials <folder> --scenario problem
python release.py                                 # dist/universal-exam-cram-coach-flash.zip + SHA256SUMS.txt
```

结构：`skills/universal-exam-cram-coach/` 就是可安装的技能本身，没有别的东西（`SKILL.md`、`coach.py`、`coach/`：`extract` → `chapters` → `questions` → `units` → `figures` → `guard` → `index` → `state` → `cli`，以及 `LICENSE`）；`tests/test_skill_surface.py` 保证它始终小巧、离线、能通过安全审计。`eval/` 用预先写好的会话脚本驱动真实智能体。`docs/` 里有[教学方法](teaching-method.md)、[研究计划](research-plan.md)、[模型实测](weak-model-test.md)和更早的报告。版本历史：[CHANGELOG.zh.md](../CHANGELOG.zh.md)。
