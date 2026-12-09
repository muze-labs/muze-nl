---
title: "Colour"
group: "Foundations"
order: 1
---

Use `--paper` and `--ink` for the page and its text. `--soft` groups supporting information; `--line` divides adjacent items. Reserve `--accent` for links, rules and emphasis. Metadata uses `--muted`.

The DS takes its primary and support colours from the Muze tokens. Follow the browser’s reported preference and use dark when it supplies neither light nor dark. A saved choice takes priority. The **Light / dark** control in the masthead switches both sets of colours together.

| Token | Light | Dark |
| --- | --- | --- |
| `--paper` | `#f7f4ee` | `#151515` |
| `--ink` | `#171a20` | `#f2eee7` |
| `--muted` | `#657080` | `#aaa9a6` |
| `--line` | `#cfd2d4` | `#3a3a38` |
| `--soft` | `#ece9e2` | `#222220` |
| `--accent` | `#940f20` | `#ff9099` |

Use `--accent` for red text and the wordmark dot. For a solid red button, use `--button-ink` for its label. Each pairing exceeds the [WCAG AAA target for normal text](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html) of 7:1.

| Contrast pairing | Light | Dark |
| --- | ---: | ---: |
| Red on the page (`--paper`) | 8.15:1 | 8.44:1 |
| Red on an inset (`--soft`) | 7.38:1 | 7.36:1 |
| Button label on red | 8.94:1 | 8.05:1 |
