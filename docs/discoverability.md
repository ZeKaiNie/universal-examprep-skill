# 只有仓库所有者能改的设置

中文 · [English](discoverability.en.md)

Google 是这个仓库最大的访问来源（最近 14 天 139 位独立访客，比从 GitHub 站内来的还多）。下面五项设置决定了 Google、GitHub 搜索和链接预览里显示什么。只有所有者的账号能改，全部做完大约五分钟。

## 1. 打开网站（GitHub Pages）

落地页已经放在 `docs/` 里（英文 `docs/index.html`，中文 `docs/zh/index.html`，带 `sitemap.xml`、搜索标签和结构化数据）。发布方法：

Settings → Pages → Build and deployment → Source 选 **Deploy from a branch** → Branch 选 **main**，文件夹选 **/docs** → Save。

一两分钟后就能在 `https://zekainie.github.io/universal-examprep-skill/` 打开。

## 2. Website 一栏

仓库首页 → About 旁边的齿轮 → Website 填 `https://zekainie.github.io/universal-examprep-skill/`（现在填的是发布页）。

## 3. About 简介

现在的简介写的还是 v5 的功能。建议换成下面这段（中英都有，两种语言搜索都能命中）：

```text
Exam Cram Coach · teaches the way your exam is graded. Agent Skill for Claude Code, Codex, Cursor, Antigravity: tutors from your own slides, homework, past exams & formula sheet, problem by problem, every solution from the formula, one-condition variants, page citations. 期末复习·考前突击·以题目为核心·变形题·错题本
```

## 4. Topics 标签

20 个标签位已经用满。换两处，更贴近大家实际搜索的词：

- `agent-skill`（7.6k 个仓库）→ `agent-skills`（49k 个）
- `cram`（48 个）和 `anti-hallucination`（216 个）→ `claude-code-plugin` 和 `claude-skills`

`exam-prep`、`study-tool`、`ai-tutor` 保留：按星数，这个仓库在这几个标签下已经排在前面。

## 5. 社交预览图

`assets/social-preview.png`（1280×640）是别人分享链接时显示的封面图。Settings → General → Social preview → Edit → Upload an image。

## 用命令行

第 2 到 4 项一条命令就能做完（需要用所有者账号登录 `gh`）：

```bash
gh repo edit ZeKaiNie/universal-examprep-skill \
  --homepage "https://zekainie.github.io/universal-examprep-skill/" \
  --description "Exam Cram Coach · teaches the way your exam is graded. Agent Skill for Claude Code, Codex, Cursor, Antigravity: tutors from your own slides, homework, past exams & formula sheet, problem by problem, every solution from the formula, one-condition variants, page citations. 期末复习·考前突击·以题目为核心·变形题·错题本" \
  --remove-topic agent-skill --add-topic agent-skills \
  --remove-topic cram --remove-topic anti-hallucination --add-topic claude-code-plugin --add-topic claude-skills
```

第 1 项也可以用 `gh api -X POST repos/ZeKaiNie/universal-examprep-skill/pages -f "source[branch]=main" -f "source[path]=/docs"`。第 5 项没有接口，只能在网页上传。
