---
templateEngineOverride: njk,md
tags: labResource
order: 10
title: Tools
summary: The Simply stack, sorted by how mature each part is, followed by experiments we are exploring. Production work for clients is on muze.nl.
references:
  - kind: "tools"
    title: "Simply stack"
    url: "/lab/tools.html#maturity"
  - kind: "work"
    title: "Muze projects"
    url: "/muze.nl/work.html"
summaryLinks:
  - Simply stack
  - Muze projects
---
{% from "components.njk" import contextLinks %}

[See production work on muze.nl](/muze.nl/work.html).

## Maturity

### Mature

Mature software has been running in production environments for a few years.

{{ contextLinks([
  {"kind": "tool", "title": "SimplyEdit", "url": "https://simplyedit.io"},
  {"kind": "tool", "title": "SimplyView", "url": "https://reference.simplyedit.io/simplyview"},
  {"kind": "tool", "title": "json-css-search", "url": "https://github.com/simplyedit/json-css-search"}
]) | trim }}

### Stable

Working and tested, running in production, but needs more use to become mature.

{{ contextLinks([
  {"kind": "tool", "title": "SimplyDomain", "url": "https://github.com/simplyedit/simplydomain"}
]) | trim }}

### Beta

Working and tested, but not yet in production. APIs may still change.

{{ contextLinks([
  {"kind": "tool", "title": "SimplyPresent", "url": "https://github.com/simplyedit/simplypresent"},
  {"kind": "tool", "title": "jsontag", "url": "https://github.com/muze-nl/jsontag"},
  {"kind": "tool", "title": "od-jsontag", "url": "https://github.com/muze-nl/od-jsontag"},
  {"kind": "tool", "title": "jaqt", "url": "https://github.com/muze-nl/jaqt"}
]) | trim }}

### Alpha

Experimental; APIs will change, often frequently.

{{ contextLinks([
  {"kind": "tool", "title": "SimplyStore", "url": "https://github.com/simplyedit/simplystore"},
  {"kind": "tool", "title": "SimplyCode", "url": "https://github.com/simplyedit/simplycode"},
  {"kind": "tool", "title": "MetroJS", "url": "https://metro.muze.nl/"},
  {"kind": "tool", "title": "oldm", "url": "https://github.com/muze-nl/oldm"},
  {"kind": "tool", "title": "jsfs", "url": "https://github.com/muze-nl/jsfs"}
]) | trim }}

## Experiments

### SimplyStore

A deliberately simpler data backend and API. The dataset is kept directly available to queries, with JSONTag providing an on-ramp toward semantically meaningful data.

{{ contextLinks([
  {"kind": "source", "title": "SimplyStore", "url": "https://github.com/SimplyEdit/SimplyStore"},
  {"kind": "package", "title": "npm", "url": "https://www.npmjs.com/package/@muze-nl/simplystore"}
]) | trim }}

### MetroJS

A Fetch-compatible HTTP client with middleware. It adds reusable clients, composition and optional OAuth/OIDC support without replacing the browser's Request and Response model.

{{ contextLinks([
  {"kind": "docs", "title": "MetroJS", "url": "https://metro.muze.nl/"},
  {"kind": "source", "title": "GitHub", "url": "https://github.com/muze-nl/metro"}
]) | trim }}

### SimplyFlow

We're experimenting with a different way to build reactive web interfaces without a large framework. SimplyFlow builds on things we've learned from SimplyView and SimplyEdit. We're using it to find out whether there's a simpler way forward.

{{ contextLinks([
  {"kind": "experiment", "title": "SimplyFlow", "url": "https://github.com/SimplyEdit/simplyflow"},
  {"kind": "related", "title": "SimplyView", "url": "https://github.com/SimplyEdit/SimplyView"},
  {"kind": "related", "title": "SimplyEdit", "url": "https://simplyedit.io/"}
]) | trim }}

### Hope / Cobalt

An experiment in separating text from markup and allowing overlapping annotations. Hope was the early prototype; Cobalt continued the idea.

{{ contextLinks([
  {"kind": "prototype", "title": "Hope", "url": "https://poef.github.io/hope/"},
  {"kind": "source", "title": "Cobalt", "url": "https://github.com/poef/cobalt/"}
]) | trim }}
