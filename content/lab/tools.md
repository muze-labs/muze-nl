---
tags: labResource
order: 10
title: Tools
summary: The Simply stack, sorted by how mature each part is, followed by experiments we are exploring. Production work for clients is on muze.nl.
---

[See production work on muze.nl](/muze.nl/work.html).

## Maturity

### Mature

Mature software has been running in production environments for a few years.

[tool SimplyEdit](https://simplyedit.io) · [tool SimplyView](https://reference.simplyedit.io/simplyview) · [tool json-css-search](https://github.com/simplyedit/json-css-search)

### Stable

Working and tested, running in production, but needs more use to become mature.

[tool SimplyDomain](https://github.com/simplyedit/simplydomain)

### Beta

Working and tested, but not yet in production. APIs may still change.

[tool SimplyPresent](https://github.com/simplyedit/simplypresent) · [tool jsontag](https://github.com/muze-nl/jsontag) · [tool od-jsontag](https://github.com/muze-nl/od-jsontag) · [tool jaqt](https://github.com/muze-nl/jaqt)

### Alpha

Experimental; APIs will change, often frequently.

[tool SimplyStore](https://github.com/simplyedit/simplystore) · [tool SimplyCode](https://github.com/simplyedit/simplycode) · [tool MetroJS](https://metro.muze.nl/) · [tool oldm](https://github.com/muze-nl/oldm) · [tool jsfs](https://github.com/muze-nl/jsfs)

## Experiments

### SimplyStore

A deliberately simpler data backend and API. The dataset is kept directly available to queries, with JSONTag providing an on-ramp toward semantically meaningful data.

[source SimplyStore](https://github.com/SimplyEdit/SimplyStore) · [package npm](https://www.npmjs.com/package/@muze-nl/simplystore)

### MetroJS

A Fetch-compatible HTTP client with middleware. It adds reusable clients, composition and optional OAuth/OIDC support without replacing the browser's Request and Response model.

[docs MetroJS](https://metro.muze.nl/) · [source GitHub](https://github.com/muze-nl/metro)

### SimplyFlow

We're experimenting with a different way to build reactive web interfaces without a large framework. SimplyFlow builds on things we've learned from SimplyView and SimplyEdit. We're using it to find out whether there's a simpler way forward.

[experiment SimplyFlow](https://github.com/SimplyEdit/simplyflow) · [related SimplyView](https://github.com/SimplyEdit/SimplyView)

### Hope / Cobalt

An experiment in separating text from markup and allowing overlapping annotations. Hope was the early prototype; Cobalt continued the idea.

[prototype Hope](https://poef.github.io/hope/) · [source Cobalt](https://github.com/poef/cobalt/)
