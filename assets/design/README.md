# Design files · 设计稿

The images in `assets/` are drawn as HTML pages here and exported with headless Chrome, so the text in them can be edited and stays sharp.
`assets/` 里的图都是这里的 HTML 页面导出的，文字可以直接改，导出后也清晰。

| Page · 页面 | Output · 输出 | Command · 命令 |
|---|---|---|
| `hero.html` | `hero-en.png`, `hero-zh.png` (1920×900) | `python export.py hero.html ../hero-en.png 1280 600 1920 lang=en` |
| `how-it-works.html` | `how-it-works-en.png`, `how-it-works-zh.png` (1920×858) | `python export.py how-it-works.html ../how-it-works-en.png 1280 572 1920 lang=en` |
| `social.html` | `social-preview.png` (1280×640) | `python export.py social.html ../social-preview.png 1280 640 1280` |

Use `lang=zh` for the Chinese version. 中文版把参数换成 `lang=zh`。

`brand.css` holds the colors and fonts: cream exam paper, black ink, orange accent and the grader's red pen. The landing page `docs/site.css` uses the same colors.
`brand.css` 定义颜色和字体：米色试卷、黑色墨水、橙色主色和阅卷红笔。落地页 `docs/site.css` 用同一套颜色。

The fonts are the Windows ones (Segoe UI Variable, Ink Free, STKaiti, Cambria Math); on other systems the fallbacks in `brand.css` are used and the layout may shift slightly.
字体用的是 Windows 自带的（Segoe UI Variable、Ink Free、华文楷体、Cambria Math）；在其他系统上会用 `brand.css` 里的后备字体，版面可能略有变化。
