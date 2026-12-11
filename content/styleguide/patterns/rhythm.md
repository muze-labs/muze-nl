---
title: "Columns, spacing and vertical rhythm"
group: "Foundations"
order: 3
---

One grid line is `--ds-line-height` (1.6rem). The DS sets `--ds-space` to that line height. Use its divisions (`-d4`, `-d3`, `-d2`) for details and its multiples (`-x2`, `-x3`, `-x4`) between groups.

The short rules show spacing token widths. The bands beneath them show how the page columns wrap. Use a whole number of lines for image heights wherever neighbouring columns need to align.

In side-by-side editorial lists, each title, summary, byline and row of reference links takes a whole number of lines. Between entries, half a line on either side of the divider adds up to one line. The divider sits inside that space so its thickness cannot shift the next entry.

Use the same column starts across neighbouring sections. The shared `--muze-columns` template has three equal columns above 1050px, two from 761px and one at 760px and below. Set the column gap to `--muze-gutter`. On the wide homepage, the featured photograph begins above Writing, and Meet us starts above Elsewhere.

On project pages, profiles and Lab articles, leave one grid line between paragraphs or before the next heading. Keep the heading with the text it introduces. In archives, the title, summary, byline and references follow each other on whole lines. Draw dividers inside the padding so later rows stay on the grid.
