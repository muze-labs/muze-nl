---
title: "Colour"
group: "Foundations"
order: 1
---

The light theme pairs a warm newsprint ground (`--muze-paper`) with near-black type (`--muze-ink`). `--muze-soft` groups supporting information; `--muze-line` divides adjacent items. Reserve `--muze-accent` for links and emphasis. The red editorial lines use `--muze-rule`, which takes the original dark-theme red on charcoal. Metadata uses `--muze-muted`.

The DS takes its primary and support colours from the Muze tokens. Follow the browser’s reported preference and use dark when it supplies neither light nor dark. A saved choice takes priority. The **Light / dark** control in the masthead switches both sets of colours together.

| Token | Light | Dark |
| --- | --- | --- |
| `--muze-paper` | `#f2eddf` | `#151515` |
| `--muze-ink` | `#171a20` | `#f2eee7` |
| `--muze-muted` | `#657080` | `#aaa9a6` |
| `--muze-line` | `#cfd2d4` | `#3a3a38` |
| `--muze-soft` | `#ece6d8` | `#222220` |
| `--muze-accent` | `#940f20` | `#ff9099` |
| `--muze-rule` | `#940f20` | `#ff4252` |

Use `--muze-accent` for red text and the wordmark dot. For a solid red button, use `--muze-button-ink` for its label. Each pairing exceeds the [WCAG AAA target for normal text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html) of 7:1.

| Contrast pairing | Light | Dark |
| --- | ---: | ---: |
| Red on the page (`--muze-paper`) | 7.65:1 | 8.44:1 |
| Red on an inset (`--muze-soft`) | 7.19:1 | 7.36:1 |
| Button label on red | 8.94:1 | 8.05:1 |
