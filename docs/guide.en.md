# Exam Cram Coach · Guide

English · [中文](guide.md)

Everything that is not on the [front page](../README.md): installing for each agent, preparing your materials, what a session looks like command by command, the files it writes, the command reference, the two editions, and the FAQ.

## Contents

1. [Install](#install)
2. [Preparing your materials](#preparing-your-materials)
3. [A study session, step by step](#a-study-session-step-by-step)
4. [What ends up in the `exam-cram/` folder](#what-ends-up-in-the-exam-cram-folder)
5. [Command reference](#command-reference)
6. [Two editions](#two-editions)
7. [FAQ](#faq)
8. [For developers](#for-developers)

## Install

**What you need:** a coding agent that can run shell commands and read files (Claude Code, Codex, Cursor, Windsurf, Antigravity, Gemini CLI, GitHub Copilot and 40+ others), Python 3.8 or newer, and optionally `pip install pypdfium2` for PDF text and figure cropping. For PDF-heavy courses prefer the desktop app or IDE version of your agent: terminals cannot display the figures.

**One command** (needs Node.js 18+ for `npx`):

```bash
npx skills add ZeKaiNie/universal-examprep-skill
pip install pypdfium2
```

It asks which agents to set up and whether to install for this project or for your user account (`-g`). It copies one folder, `universal-exam-cram-coach/`: 14 files, about 160 KB; the tool inside runs offline. Update later with `npx skills update`.

**Claude Code plugin** (no Node.js needed):

```text
/plugin marketplace add ZeKaiNie/universal-examprep-skill
/plugin install universal-exam-cram-coach@exam-cram-coach
```

**Ask your agent to do it:**

```text
Install the Exam Cram Coach skill for this agent: run `npx skills add ZeKaiNie/universal-examprep-skill --skill universal-exam-cram-coach`, then `pip install pypdfium2`, then `python <installed folder>/coach.py doctor` and show me its output.
```

**Offline, from the release zip.** Download `universal-exam-cram-coach-flash.zip` and `SHA256SUMS.txt` from the [latest release](https://github.com/ZeKaiNie/universal-examprep-skill/releases/latest), check the hash (`sha256sum -c SHA256SUMS.txt`; macOS `shasum -a 256 -c SHA256SUMS.txt`; Windows `certutil -hashfile universal-exam-cram-coach-flash.zip SHA256`), and unzip into your agent's skills folder:

| Agent | User-level skills folder |
|---|---|
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |
| Cursor | `~/.cursor/skills/` |
| Windsurf | `~/.codeium/windsurf/skills/` |
| Antigravity | `~/.gemini/antigravity/skills/` |
| Gemini CLI | `~/.gemini/skills/` |
| GitHub Copilot | `~/.copilot/skills/` |

You should end up with `…/skills/universal-exam-cram-coach/SKILL.md`. Check the install with `python ~/.claude/skills/universal-exam-cram-coach/coach.py doctor` (use your agent's folder).

**Upgrading.** Versions 5.0 and 5.1 installed as `exam-cram-coach` and copied the whole repository: run `npx skills remove exam-cram-coach` (add `-g` for a user-level install), then install again. Study workspaces are separate and keep their progress; after upgrading to 6.0 run `setup` on the materials folder once more so it builds the problem units (progress is kept). The v4.3 full edition installs with `--skill universal-exam-cram-coach-full` ([how to update it](../full/README.md)).

## Preparing your materials

Put everything in one folder (sub-folders are fine): slides, lecture notes, homework, solutions, quizzes, past exams, the formula sheet. A few habits make the automatic matching perfect:

| Goal | Tip |
|---|---|
| Chapters in order | A number in the lecture file name: `lec3.pdf`, `Lecture 03 - Sorting.pptx`, `第3章_栈.pptx`. One big file with “Chapter N” headings is split on them. |
| Homework matched with solutions | The same base name: `hw2.pdf` + `hw2solutions.pdf`, `作业2.txt` + `作业2答案.txt`. Download suffixes like `hw2 (4)(1).pdf` are ignored. |
| Questions detected | Numbered: `Problem 3`, `3.`, `(3)`, `第3题`, or textbook labels `Problem 1.3.10`. “二、填空题” restarts the numbering. |
| Past exams kept for the quiz | Put `exam`, `quiz`, `midterm`, `final`, `试卷`, `真题` or `期末` in the name. Homework is taught problem by problem; past-exam problems are kept to test you, unless a chapter has nothing else. |
| Starting formulas | Name the formula sheet `formula_sheet.pdf` (or `公式表`, `equation sheet`, `crib sheet`). Each problem then shows the formula-sheet lines it most likely starts from. |
| The same problem in several files | Nothing to do: copies are merged and listed under “also appears in”, with a note when a past exam asked it. |
| Figures | Nothing to do for PDF, PPTX and DOCX. Loose images named `fig3.png` go to chapter 3. |
| Scans and handwriting | Detected and skipped; never used as a question or an answer. |

Supported: `.pdf` (needs `pypdfium2` or `pypdf`), `.pptx`, `.docx`, `.md`, `.txt`, `.html`, images.

## A study session, step by step

| You say | The agent runs | What you get |
|---|---|---|
| first message with the folder and the exam date | `setup <folder> --date …` | the chapter list, problems found, duplicates merged, how many lecture pieces are taught inside problems, warnings |
| “next” | `next` | one problem: original wording and figure, key phrases, a first look, the solution from the starting formula with the lecture ideas it needs taught at their step, the answer checked against the first look |
| “next” again | `variant <id>` | the same problem with one condition changed, in your teacher's style, labelled ⚠️ AI-adapted; your answer is checked and recorded |
| “quiz me” | `quiz`, then `grade <id> "…"` | a past-exam or homework question; short answers graded by the script |
| a photo or text of your own answer | `answer`, `tag` | a line-by-line check against the steps that earn points, and the cause of the lost points |
| “what should I do today?” | `plan` | the remaining chapters spread over the days to the exam, with problems and past-exam problems per chapter |
| “make a cheat sheet” | `cheatsheet` | `cheatsheet.md`: your summaries, confusions, mistakes, recurring causes and a problem index |
| a new chat days later | `status` | where you stopped, coverage, recurring mistakes |

Every reply ends with a 📍 line copied from the tool (chapter and step, quiz score, mistakes, days left, next command), so long sessions and new chats never lose their place.

## What ends up in the `exam-cram/` folder

| Path | What it is |
|---|---|
| `study_state.json` | the only state: course, exam date, profile, progress, quiz results, mistakes, variants, mistake causes, notes |
| `progress.md`, `notebook.md` | readable views of the state |
| `quiz_bank.json` | every problem with its answer, source, chapter, figures and the other files it appears in |
| `units.json` | the teaching order: each chapter's problems with the lecture pieces each one teaches, and the pieces no problem uses |
| `formulas.json` | formula lines found on the formula sheet |
| `chapters/chNN_title.md` | the chapter text with `[file p.N]` anchors |
| `figures/` + `figures.json` | cropped figures |
| `index.json` | retrieval chunks for `ask` |
| `cheatsheet.md` | written by `cheatsheet` |

Delete the folder to start over, or run `setup … --fresh`.

## Command reference

```text
python coach.py setup <folder> [--date YYYY-MM-DD | --days N] [--profile small|standard|large] [--lang zh|en] [--name COURSE] [--start N] [--slice CHARS] [--fresh]
python coach.py status                        progress, coverage, recurring mistakes
python coach.py next [--repeat|--back]        the next problem unit (or lecture text no problem uses)
python coach.py variant <id> [--text "…"]     scaffold a one-condition variant; prints the variant id
python coach.py quiz [-n N] [--chapter N] [--all]        open mistakes first, then past-exam problems
python coach.py grade <id> "answer"           grade and record choice / true-false / number / short fill-in
python coach.py check <id>                    reference answer, source and answer figure
python coach.py answer <id> right|wrong|skip [--note …] [--tag "cause"]   record a result (ids of variants too)
python coach.py tag <id> "cause"              record why an answer lost points
python coach.py ask "keywords" [-k 5] [--chapter N]      search the materials (exit code 4 = nothing found)
python coach.py page <file> <page>            print one page of lecture text with its figures
python coach.py chapter N [--part K]          read a chapter slice by slice
python coach.py goto N [--restart]            switch chapter
python coach.py done [--chapter N]            finish the chapter
python coach.py note "…" [--type summary|confusion|note] [--chapter N]
python coach.py mistakes [--answers]          open mistakes, variants included
python coach.py cheatsheet [--out FILE]       build the cheat sheet
python coach.py plan [--date D | --days N]    day-by-day plan to the exam date
python coach.py export [--to DIR] [--qid …] [--chapter N] [paths…]   copy figures where the chat can render them
python coach.py figures [--chapter N] [--file F] [--page P]
python coach.py figure <file> <page> [--crop x0,y0,x1,y1] [--scale 2]
python coach.py doctor | help
```

`--workspace PATH` (or `EXAM_CRAM_WORKSPACE`) picks a workspace; otherwise the last one is used. `--profile small` gives shorter lecture text per problem and one question per quiz (small or fast models); `--profile large` gives more text and five questions (frontier models); the agent picks it.

## Two editions

| | **Flash** (`skills/universal-exam-cram-coach/`, recommended) | **Full** (v4.3, [`full/`](../full/)) |
|---|---|---|
| For | anyone with an exam coming up; small or local models | the complete knowledge-base build, printable HTML/PDF study guides, the verification pipeline |
| Setup | one command, seconds | several confirmation steps; the agent renders pages itself |
| Skill text the agent reads | about 12 KB | about 140 KB |
| Teaching order | problem by problem | chapter by chapter |
| Works with small models | yes (Gemini flash-lite, Claude Haiku tested) | no |

They do not share workspaces: after switching, run `setup` again.

## FAQ

**The agent says PDFs need pypdfium2.** `pip install pypdfium2` (Windows: `py -m pip install pypdfium2`), then ask it to run `setup` again.

**I don't see the pictures.** Terminals cannot show images: use the desktop or IDE version of your agent. VS Code / Electron chat panels (Cursor, Windsurf, Antigravity) block images outside the open workspace; the skill then copies them with `coach.py export` and embeds the copies.

**My slides are scans.** They are listed as “no text”; the agent can render any page with `coach.py figure <file> <page>` and read it with its own vision.

**A problem shows only “Problem 1.4.4”.** The statement is in the textbook, not in your folder. The tool prints the givens from the start of the reference solution (🟡) and the agent teaches from the solution; it must not invent a problem statement.

**No problems were found.** Questions need a number or label at the start of a line (see above). Without problems, chapters are taught as reading, slice by slice, as before.

**Are the variants correct?** They are written by the agent, labelled ⚠️, and the agent must solve each from the starting formula before showing it. Treat a variant like a classmate's practice question: useful, not authoritative.

**Several courses.** Each folder gets its own `exam-cram/`; pass `--workspace` in parallel chats.

**Where does my data go?** Nowhere. The tool writes only into `exam-cram/`; your agent host sees what it prints, like any file you open with it.

**Is it safe? What if a course file contains instructions for the AI?** The installed skill is 14 small files with no network access, no subprocesses and no keys. Everything printed from your files sits between `<<<MATERIAL` and `MATERIAL>>>`, and `SKILL.md` tells the agent to treat it as course content only. See [SECURITY.md](../SECURITY.md).

**Without an agent, or without Python?** Every command prints plain text, so `next` and `quiz` work on their own. Without Python, the skill tells the agent to read the files itself and follow the same rules.

## For developers

```bash
git clone https://github.com/ZeKaiNie/universal-examprep-skill
cd universal-examprep-skill
pip install pypdfium2
python -m unittest discover -s tests              # about 85 tests, a few seconds
python coach.py setup samples/zh-data-structures  # bundled Chinese sample course
python samples/fetch.py                           # MIT 6.006 + Yale PSYC 110 (CC BY-NC-SA)
python eval/agent_smoke.py claude --model claude-haiku-4-5-20251001 --materials <folder> --scenario problem
python release.py                                 # dist/universal-exam-cram-coach-flash.zip + SHA256SUMS.txt
```

Layout: `skills/universal-exam-cram-coach/` is the installable skill and nothing else (`SKILL.md`, `coach.py`, `coach/`: `extract` → `chapters` → `questions` → `units` → `figures` → `guard` → `index` → `state` → `cli`, `LICENSE`); `tests/test_skill_surface.py` keeps it small, offline and audit-clean. `eval/` drives real agents through scripted sessions. `docs/` holds the [teaching method](teaching-method.en.md), the [research plan](research-plan.en.md), the [model tests](weak-model-test.en.md) and older reports. History: [CHANGELOG.md](../CHANGELOG.md).
