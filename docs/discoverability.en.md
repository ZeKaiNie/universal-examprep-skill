# Settings only the repository owner can change

English · [中文](discoverability.md)

Google is this repository's largest source of visitors (139 unique visitors in the last 14 days, ahead of github.com itself). The five settings below decide what Google, GitHub search and link previews show. Only the owner's account can change them; together they take about five minutes.

## 1. Turn on the website (GitHub Pages)

The landing page is ready in `docs/` (English at `docs/index.html`, Chinese at `docs/zh/index.html`, with `sitemap.xml`, search tags and structured data). To publish it:

Settings → Pages → Build and deployment → Source: **Deploy from a branch** → Branch: **main**, folder **/docs** → Save.

After a minute or two it is live at `https://zekainie.github.io/universal-examprep-skill/`.

## 2. Website field

Repository home page → the gear icon next to About → Website: `https://zekainie.github.io/universal-examprep-skill/` (it currently points to the releases page).

## 3. About description

The current description still lists the v5 features. Suggested replacement (English and Chinese, so searches in either language match):

```text
Exam Cram Coach · teaches the way your exam is graded. Agent Skill for Claude Code, Codex, Cursor, Antigravity: tutors from your own slides, homework, past exams & formula sheet, problem by problem, every solution from the formula, one-condition variants, page citations. 期末复习·考前突击·以题目为核心·变形题·错题本
```

## 4. Topics

All 20 topic slots are used. Two swaps match what people search for:

- `agent-skill` (7.6k repositories) → `agent-skills` (49k)
- `cram` (48) and `anti-hallucination` (216) → `claude-code-plugin` and `claude-skills`

Keep `exam-prep`, `study-tool` and `ai-tutor`: the repository already ranks near the top of each by stars.

## 5. Social preview image

`assets/social-preview.png` (1280×640) is the picture shown when someone shares the link. Settings → General → Social preview → Edit → Upload an image.

## From the command line

Items 2 to 4 in one command (needs `gh` logged in as the owner):

```bash
gh repo edit ZeKaiNie/universal-examprep-skill \
  --homepage "https://zekainie.github.io/universal-examprep-skill/" \
  --description "Exam Cram Coach · teaches the way your exam is graded. Agent Skill for Claude Code, Codex, Cursor, Antigravity: tutors from your own slides, homework, past exams & formula sheet, problem by problem, every solution from the formula, one-condition variants, page citations. 期末复习·考前突击·以题目为核心·变形题·错题本" \
  --remove-topic agent-skill --add-topic agent-skills \
  --remove-topic cram --remove-topic anti-hallucination --add-topic claude-code-plugin --add-topic claude-skills
```

Item 1 can be done with `gh api -X POST repos/ZeKaiNie/universal-examprep-skill/pages -f "source[branch]=main" -f "source[path]=/docs"`. Item 5 has no API and must be uploaded in the browser.
