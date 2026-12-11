import { cp, mkdir } from "node:fs/promises";
import path from "node:path";
import { parseDocument, DomUtils } from "htmlparser2";

const sites = { "muze.nl": "muze.nl", lab: "lab.muze.nl" };

function contextReferences(data) {
  const links = [...(data.references || [])];
  if (data.external && !links.some(link => link.url === data.external)) {
    links.push({ kind: "source", title: data.sourceName || new URL(data.external).hostname, url: data.external });
  }
  for (const topic of data.topics || []) {
    const title = topic.replaceAll("-", " ").replace(/\bai\b/g, "AI").replace(/^./, c => c.toUpperCase());
    links.push({ kind: "topic", title, url: "/lab/elsewhere.html?topic=" + encodeURIComponent(topic) });
  }
  return links;
}

export default function (config) {
  const preview = process.env.ELEVENTY_RUN_MODE === "serve";
  const output = preview ? "_preview" : "_site";

  config.addGlobalData("layout", "page.njk");
  config.addGlobalData("eleventyComputed", {
    contextReferences,
    permalink: data => {
      if (data.tags?.includes("note") && data.approved !== true) return false;
      return data.page.filePathStem + ".html";
    },
    site: data => data.page.filePathStem.split("/")[1],
  });
  config.addFilter("summaryLinks", data => {
    const links = [...data.contextReferences, ...(data.technology || [])];
    return (data.summaryLinks || []).map(key => {
      const matches = links.filter(link => link.title === key || link.url === key);
      if (matches.length !== 1) {
        throw new Error(`${data.page.inputPath}: summaryLinks entry "${key}" must identify one reference by title or URL.`);
      }
      return matches[0];
    });
  });
  config.addFilter("ordered", items => [...items].sort((a, b) =>
    (a.data.order ?? 100) - (b.data.order ?? 100) || a.data.title.localeCompare(b.data.title)
  ));
  config.addFilter("values", (items, key) => [...new Set(items.flatMap(item => item.data[key]))].sort());
  config.addCollection("weekly", api => api.getFilteredByTag("note")
    .filter(item => item.data.approved === true)
    .sort((a, b) => b.date - a.date));
  config.addFilter("isoDay", date => date.toISOString().slice(0, 10));

  // Assemble the long-form contents from the rendered Markdown, including linked headings.
  config.addFilter("articleContents", (html) => {
    const doc = parseDocument(html);
    const headings = DomUtils.getElementsByTagName("h2", doc.children);
    if (headings.length < 2) return { html, links: [] };
    const used = new Set(DomUtils.findAll(el => el.attribs.id, doc.children).map(el => el.attribs.id));
    const links = headings.map(el => {
      const title = DomUtils.textContent(el).trim();
      if (!el.attribs.id) {
        const stem = config.getFilter("slugify")(title) || "section";
        let id = stem;
        for (let n = 2; used.has(id); n++) id = stem + "-" + n;
        el.attribs.id = id;
        used.add(id);
      }
      return { title, id: el.attribs.id };
    });
    return { html: DomUtils.getInnerHTML(doc), links };
  });

  // Content uses one path per page in both builds. Published sites have separate roots.
  config.addTransform("site-links", function (html) {
    if (!this.page.outputPath || !this.page.outputPath.endsWith(".html")) return html;
    const site = this.page.url.split("/")[1];
    return html.replace(/\b(href|src)="\/(muze\.nl|lab)\//g, (original, attr, target) => {
      if (preview) return original;
      const origin = target === site ? "" : "https://" + sites[target];
      return attr + '="' + origin + "/";
    });
  });
  config.addPassthroughCopy({
    "styleguide/assets": "styleguide/assets",
    "assets/muze.css": "styleguide/assets/muze.css",
    "assets/the-ds.css": "styleguide/assets/the-ds.css",
    "assets/theme.css": "styleguide/assets/theme.css",
    "assets/wordmark.css": "styleguide/assets/wordmark.css",
    "assets/contents.css": "styleguide/assets/contents.css",
    "assets/site.js": "styleguide/assets/site.js",
    "assets/images/auke.webp": "styleguide/assets/auke.webp",
    "assets/images/nieuwland.webp": "styleguide/assets/nieuwland.webp",
  });
  // Each output is a self-contained document root with real files, including on Windows.
  for (const dir of ["assets", "brand/muze-logo-bundle/svg"]) config.addWatchTarget(dir);
  config.on("eleventy.after", async () => {
    for (const site of Object.keys(sites)) {
      const dest = path.join(output, site, "assets");
      await mkdir(dest, { recursive: true });
      await cp("assets", dest, { recursive: true });
      await cp("brand/muze-logo-bundle/svg", path.join(dest, "logo"), { recursive: true });
    }
  });
  config.setServerOptions({
    onRequest: { "/": () => ({ status: 302, headers: { Location: "/muze.nl/" }, body: "" }) },
    messageOnStart: ({ options }) =>
      `Muze: http://localhost:${options.port}/muze.nl/\nLab:  http://localhost:${options.port}/lab/\nGuide: http://localhost:${options.port}/styleguide/`,
  });
  return { dir: { input: "content", output }, markdownTemplateEngine: false };
}
