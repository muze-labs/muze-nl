# Muze websites

The company site and the lab share Eleventy layouts, the approved Muze wordmark and The DS stylesheet. Each builds to its own static document root.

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
- **Lab pages** for Spiral Lifecycle, data sovereignty, tools and influences are in `content/lab/`. Shared HTML layouts live in `content/_includes/`. Use links such as `/muze.nl/work/meent.html` and `/lab/now.html` in Markdown to link across the two sites.

## Images

The MEENT feature uses an illustrative photograph of solar rooftops in Nieuwland, Amersfoort, by [Eneco Group](https://www.flickr.com/photos/52771707@N07/5600325194/), under [CC BY 2.0](https://creativecommons.org/licenses/by/2.0/). The image was resized and converted to WebP; the layout crops it to fit. Team portraits come from the existing muze.nl team pages. Logo sources, exports and font licences are in `brand/muze-logo-bundle/`.
