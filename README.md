<div align="center">

<img src="assets/hero-en.png" width="100%" alt="Exam Cram Coach teaches the way your exam is graded: an exam answer marked +1 for each step, starting from the formula sheet, and a variant on a sticky note." />

# Exam Cram Coach

An open-source tutoring skill for Claude Code, Codex, Cursor, Windsurf, Antigravity and Gemini CLI. Give it your slides, homework, solutions, past exams and formula sheet; it teaches you through those problems, one at a time.

English · [中文](README.zh.md)

[![stars](https://img.shields.io/github/stars/ZeKaiNie/universal-examprep-skill?style=flat&color=blue)](https://github.com/ZeKaiNie/universal-examprep-skill/stargazers)
[![skills.sh installs](https://skills.sh/b/zekainie/universal-examprep-skill)](https://skills.sh/zekainie/universal-examprep-skill/universal-exam-cram-coach)
[![release](https://img.shields.io/github/v/release/ZeKaiNie/universal-examprep-skill?label=release&color=orange)](https://github.com/ZeKaiNie/universal-examprep-skill/releases/latest)
[![MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
[![CI](https://github.com/ZeKaiNie/universal-examprep-skill/actions/workflows/ci.yml/badge.svg)](https://github.com/ZeKaiNie/universal-examprep-skill/actions)
<br>
[![Mentioned in Awesome Claude Code](https://awesome.re/mentioned-badge.svg)](https://github.com/hesreallyhim/awesome-claude-code)
[![Featured in Awesome Agent Skills](https://img.shields.io/badge/Featured_in-Awesome_Agent_Skills-8A2BE2?style=flat&logo=github)](https://github.com/VoltAgent/awesome-agent-skills)
[![Featured in Awesome Gemini CLI](https://img.shields.io/badge/Featured_in-Awesome_Gemini_CLI-4285F4?style=flat&logo=google)](https://github.com/Piebald-AI/awesome-gemini-cli)

```bash
npx skills add ZeKaiNie/universal-examprep-skill
```

</div>

## Why another study tool?

Most AI study tools summarize your lectures into notes and flashcards. Your exam does not ask you to recall a summary. It gives you a homework problem with one condition changed and gives a point for every correct step. Exam Cram Coach teaches for that exam:

| | What it does |
|---|---|
| **Problem first** | You learn through the course's own problems, one at a time. Each lecture idea is taught inside the first problem that needs it, once. The same problem in three handouts is solved once. `status` shows how many problems and lecture pieces you have covered. |
| **Start from the formula** | Every solution, variants included, starts from the formula-sheet line or the lecture definition (cited), then sets it up, then computes. Never from a result you derived earlier. |
| **First look** | Before the derivation: two to four sentences on what the answer should look like. After it: a one-line check. |
| **One-condition variants** | After each problem, the same problem with one thing changed (uniform → non-uniform, solid → hollow, field → potential), written like your teacher writes. Past-exam problems are kept back to test you. |
| **Exam-language bridge** | The original wording stays. The phrases that decide a variable are mapped to their meaning, and you get a sentence you can write on the exam. Made for students taking exams in a second language. |
| **Grades like the grader** | Short answers are graded by the script. Your own written work is checked line by line against the steps that earn points, and the cause of each lost point is tracked. |
| **Every fact cited** | `file p.N` on each fact, 🟡 for what the AI added, ⚠️ for any answer your materials do not contain. |

These rules come from one student's feedback over a semester of real exams. In one quiz the student lost 17.5 points, and 16.5 of them came from one habit: on a problem with a changed condition, they plugged numbers into a remembered result formula instead of starting from the general formula. [The teaching method](docs/teaching-method.en.md) explains each rule, where it came from, and the learning research behind it.

## How it works

<img src="assets/how-it-works-en.png" width="100%" alt="How it works. 1, your folder: slides, homework with solutions, past exams and the formula sheet go in as they are. 2, problem units: setup attaches each lecture piece to the first problem that uses it, solves duplicates once and keeps other past-exam problems for the quiz. 3, one problem per reply: the problem, key phrases, first look, the solution from the starting formula, the answer, a one-condition variant, and your answer graded like the grader." />

## What one problem looks like

A real session: Claude Opus 5.5 with `--profile large`, on a small electrostatics course (one lecture, homework with solutions, a practice quiz, a formula sheet). Abridged, not reworded.

> **Problem q001** (hw1.md p.1)
>
> > A solid sphere of radius R carries uniform charge density rho. Use a spherical Gaussian surface to find the electric field inside the sphere.
>
> **What's going on:** You have a solid ball of radius **R**. Charge is spread through its whole volume. **ρ** ("rho") is the charge density, meaning the charge per unit volume. You need the electric field **E** at a point *inside* the ball, at a distance **r** from the center, where r < R.
>
> **Key phrases**
> - "uniform charge density rho" → ρ is the same everywhere, so it's a constant you can pull out of integrals.
> - "inside the sphere" → the point is at r < R. Only part of the charge is "inside" your surface.
> - "spherical Gaussian surface" → the teacher is telling you which tool to use: Gauss's law, with an imaginary sphere as the surface.
>
> **First look** 🟡 At the very center, every bit of charge has a matching bit on the opposite side pulling the other way, so **E = 0 at r = 0**. As you move outward, your imaginary sphere encloses more charge, so E grows. …
>
> **Solution**
> 1. Start from **Gauss's law**: ∮ **E**·d**A** = Q_enc / ε₀ (formula_sheet.md p.1). …
> 2. Set it up: draw an imaginary sphere of radius **r < R** centered on the ball. This is your Gaussian surface.
> 3. Left side: by symmetry, **E** points radially outward and has the same size everywhere on this sphere (lec1_electrostatics.md p.1). … ∮ **E**·d**A** = **E · 4πr²**.
>    - *Why not just use Coulomb's law?* 🟡 You'd have to add up the field from every tiny piece of the ball, which is a hard 3-D integral. …
> 4. Right side, the enclosed charge: Q = ∫ρ dV (formula_sheet.md p.1). ρ is uniform, so Q_enc = **ρ · (4/3)πr³**. Important: use the volume of *your Gaussian sphere* (radius r), not the whole ball (radius R).
> 5. Set the two sides equal: E · 4πr² = ρ(4/3)πr³ / ε₀.
> 6. Divide both sides by 4πr²: E = ρr / (3ε₀).
>
> **Answer:** **E = ρr / (3ε₀)**, pointing radially outward, for r < R (hw1_solutions.md p.1). Check against the first look: at r = 0 we get E = 0 ✓, and E grows in a straight line with r ✓.
>
> **Your turn: variant ⚠️ AI-adapted (not an original problem)**
> > A solid sphere of radius R carries uniform charge density rho. Use a spherical Gaussian surface to find the electric field **outside** the sphere (r > R).
>
> Hint: follow the same 6 steps. One step changes. Which one?
>
> `📍 ch 1/1 Electrostatics · step 1/3 · quiz 0/0 · 0/1 chapters done · 0 open mistakes · 3 day(s) to exam → python coach.py answer q001v1 right|wrong`

When the student gave up on the variant, it recorded the skip, redid the six steps from Gauss's law and marked step 4 as “the step that changes” (the enclosed charge now uses R, not r).

## Get started

1. **Install** (Node.js 18+): `npx skills add ZeKaiNie/universal-examprep-skill`, then `pip install pypdfium2` for PDFs. Also available as a Claude Code plugin or an offline zip ([guide](docs/guide.en.md#install)).
2. **Put your materials in one folder**: slides, homework, solutions, past exams, the formula sheet. Names like `hw2.pdf` / `hw2_solutions.pdf` / `practice_quiz1.pdf` / `formula_sheet.pdf` help ([tips](docs/guide.en.md#preparing-your-materials)).
3. **Send the first message**:

```text
Use the Exam Cram Coach skill. My materials are in D:\Courses\EM. The exam is on 2026-12-07, teach me from chapter 1.
```

Then just talk: “next”, “give me a variant”, “quiz me”, “here is my answer”, “what should I do today?”, “make a cheat sheet”. Every reply ends with a 📍 line that keeps your place, even in a new chat days later.

**Try the included sample in Codex.** After installing the skill, open a local clone of this repository in Codex. Try this with the [sample course](samples/zh-data-structures/):

```text
Use the Exam Cram Coach skill with samples/zh-data-structures/. Give me one homework problem about stacks or queues, cite the source file, and wait for my answer before explaining the solution.
```

## Evidence

- **Real models follow it.** In scripted sessions on the bundled courses, Claude Haiku 4.5 and Claude Opus 5.5 started solutions from the cited formula, wrote the first look, drilled one-condition variants and recorded the results, without inventing commands. Each picked the profile that fits its size (`small` / `large`). Earlier versions were also tested with Gemini flash-lite and flash. Details: [model tests](docs/weak-model-test.en.md).
- **Codex desktop (GPT-6.2 Sol).** On the bundled data structures sample, it asked a stack question and cited `作业2_栈和队列.txt` (p. 1). It waited for a simulated reply of A, marked it incorrect, and recorded the question in the mistake log.
- **Small and safe.** The installed skill is 14 files, about 160 KB. It runs offline with the Python standard library, starts no other programs and needs no API key. Text from your files is fenced as data, so instructions planted in course files are not followed. It passes the skills.sh security audits (Snyk, Socket, Gen Agent Trust Hub). See [SECURITY.md](SECURITY.md).
- **Fast.** `setup` reads a 1,000-page course in about 9 seconds and crops the figures from the PDFs.
- **Tested.** About 85 unit tests on Windows and Linux with Python 3.8 and 3.12.

## Research

We are writing this up as a paper: the design rules, the open implementation, and an evaluation on held-out exam variants with simulated students and a small human pilot. The plan and related work are in the [research plan](docs/research-plan.en.md). Ideas, course materials with exams, or pilot volunteers are welcome in [Issues](https://github.com/ZeKaiNie/universal-examprep-skill/issues).

## More

- [Guide](docs/guide.en.md): install for each agent, preparing materials, a session step by step, the command reference, FAQ.
- Two editions: **Flash** (this page, recommended) and the v4.3 **full** edition with printable study guides in [`full/`](full/README.md).
- Listed in [Awesome Claude Code](https://github.com/hesreallyhim/awesome-claude-code), [Awesome Agent Skills](https://github.com/VoltAgent/awesome-agent-skills) and [Awesome Gemini CLI](https://github.com/Piebald-AI/awesome-gemini-cli).
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

<details><summary>Keywords</summary>

exam prep · final exam · midterm · study from lecture slides · homework solutions · past papers · practice problems · problem variants · worked examples · formula sheet · AI tutor that cites sources · mistake log · cheat sheet · study plan · Agent Skill for Claude Code / Codex / Cursor / Windsurf / Antigravity / Gemini CLI · works with small models · offline · 期末复习 · 考前突击 · 以题目为核心 · 变形题 · 从公式写起 · 错题本 · 小抄 · 复习计划 · 智能体技能

</details>

## License

[MIT](LICENSE). Sample courses keep their own licenses ([samples/README.md](samples/README.md)). Good luck with your exam. 🎓

<div align="center">

<a href="https://www.star-history.com/?repos=ZeKaiNie%2Funiversal-examprep-skill&type=date&legend=top-left">
 <picture>
   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/chart?repos=ZeKaiNie/universal-examprep-skill&type=date&theme=dark&legend=top-left" />
   <img alt="Star History Chart" src="https://api.star-history.com/chart?repos=ZeKaiNie/universal-examprep-skill&type=date&legend=top-left" />
 </picture>
</a>

</div>
