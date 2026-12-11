# Muze websites

The company site, lab and style guide each build to their own static document root. The company site and lab share Eleventy layouts. All three sites use The DS stylesheet and the same typographic wordmark.

## Run locally

From the repository root with Node.js 18 or newer and npm installed:

```sh
npm ci
npm start
```

Open [muze.nl on localhost](http://localhost:8080/) or [the lab on localhost](http://localhost:8080/lab/). Both addresses appear in the terminal. The browser reloads when you save a change. Stop the server with Ctrl+C.

Run `npm run build` for the two static sites in `_site/muze.nl/` and `_site/lab/`. Local previews use `_preview/`. Local cross-site links stay on localhost. A production build points cross-site links to the corresponding domain.

## Edit content

- **Work** lives in `content/muze.nl/work/`. Copy a Markdown project, edit its title, summary and body, and keep the `project` tag. The filename sets the page address. Set its numeric `order` for the Work index. The homepage selects its hero by filename using `feature` in `content/muze.nl/index.md`. This file also holds the holiday message and featured event.
- **People** live in `content/muze.nl/people/`. Each Markdown profile supplies the name, short role, contact information and links. Shared portraits live in `assets/images/` and use the same filename stem.
- **Writing and Elsewhere** live in `content/lab/writing/` and `content/lab/elsewhere/`. Each Markdown file contains a title, author, external link and description. The homepage and lab read the same entries. Adjust `order` to choose which appear first.
- **Now** uses one dated Markdown file per weekly note in `content/lab/notes/`. Open a PR with `approved: false`; the note stays out of both sites. A Muze reviewer checks the sources, edits the note, and changes it to `approved: true` before merging. The latest approved note appears on both homepages and the lab keeps the archive. The flag records an editorial decision; review permissions are managed on GitHub.
- **Lab pages** for Spiral Lifecycle, data sovereignty, tools and influences are in `content/lab/`. Pages tagged `labResource` appear in the lab homepage’s “From the lab” section, sorted by `order`. Shared HTML layouts live in `content/_includes/`. Use links such as `/muze.nl/work/meent.html` and `/lab/now.html` in Markdown to link across the two sites.

For overview cards, put named projects and organisations in the Markdown file’s `references` list. Each item takes `kind`, `title` and `url`. Omit `url` for a visible “link pending” placeholder. For a project’s verified software dependencies, add a `technology` list using the same fields. The project page lists all of them under “Technology used”. Use the optional Markdown front matter list `summaryLinks` to choose which references, technologies, sources or topics appear on the card, in display order. Use the displayed title, or the URL if two titles match. For example, SLO uses `summaryLinks: [SLO Open Data, SimplyStore, Curriculum store]`. Aim for at most two lines in a full-width desktop layout. The same selection wraps naturally on smaller screens. The card heading opens the entry with its complete list. For external articles, `sourceName` labels the original `external` URL. Elsewhere entries also generate a `topic` link for each archive topic. A featured project can supply `featureReferences` for the text beside the hero image.

## Images

The MEENT feature uses an illustrative photograph of solar rooftops in Nieuwland, Amersfoort, by [Eneco Group](https://www.flickr.com/photos/52771707@N07/5600325194/), under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). The image was resized and converted to WebP; the layout crops it to fit. Team portraits come from the existing muze.nl team pages. Logo sources, exports and font licences are in `brand/muze-logo-bundle/`.

## Web style guide

Open [the style guide locally](http://localhost:8080/styleguide/) after `npm start`. Its independent static document root is `_site/styleguide/` after `npm run build`. It can be served at a domain root or under a directory. No hostname or deployment is configured for it.

The guide pairs Markdown and HTML specimens, using the repository’s vendored [The DS](https://www.npmjs.com/package/@muze-nl/theds). It documents the [main-branch design at b48b2bc](https://github.com/muze-labs/muze-nl/tree/b48b2bcded04dffa9865955ad248a78e2781c1d0/www). It loads the repository’s shared vendored The DS first, then the shared component stylesheet `assets/muze.css`, adapted from `www/styles.css` at that commit. Muze classes use `muze-` and Muze custom properties use `--muze-`. The shared palette lives in `assets/theme.css`. The DS supplies the `ds-` classes and `--ds-` tokens. The [Logo entry](http://localhost:8080/styleguide/#logo) shows the current masthead lettering at both sizes. All three sites render it from `content/_includes/wordmark.njk` and `assets/wordmark.css`, which add the smaller `nl` suffix to the original lettering.

Following [solid-design’s component guide](https://github.com/muze-labs/solid-design/), each pattern pairs a Markdown usage note in `content/styleguide/patterns/` with an HTML specimen of the same name in `content/_includes/guide/parts/`. The guide renders the fragment and shows its escaped source. The example page composes those same fragments. Documentation-only styling lives in `styleguide/assets/guide.css`.

The [Contents sidebar](http://localhost:8080/styleguide/#contents) documents the guide’s sticky navigation and its mobile layout. Lab articles with two or more level-two Markdown headings generate the same sidebar at build time. The company site, lab and guide share the masthead, section headings and person cards.
