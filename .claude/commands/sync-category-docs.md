---
description: Reconcile pod-categories.ttl's skos:definition/skos:scopeNote for every category against README.md's category trees and categories.md (the docs are authoritative)
---

Reconcile `pod-categories.ttl` with the category documentation. Every category concept is described in the following places, which must agree:

- **README.md**'s Personal, Organizational, Pet and Qualifier Categories trees give each concept's one-sentence summary, its name linked to its entry in `categories.md`. The three top concepts appear only as section introductions.
- **categories.md** opens each of its Personal, Organizational, Pet and Qualifier sections with a copy of README's tree of the same name, its links pointing within categories.md instead, so that the file stands alone. It then gives, for every concept including the top concepts, the same summary, followed by up to four detail lines: **Holds**, **Not here**, **Rules**, **Notes**.
- **pod-categories.ttl** carries the summary as `skos:definition` and the detail lines as `skos:scopeNote`, one `Label: text` line per field in the same order, with Markdown links reduced to their text and backticks removed. A concept carries no `rdfs:comment`.

**The docs are authoritative.** This is a one-directional sync, from the docs to `pod-categories.ttl`. When README's summary and categories.md's summary disagree, stop and report it rather than choosing one. When a summary changes, it changes in README's tree, categories.md's outline and categories.md's entry together; TTL-14's 14d fails if the two outlines drift apart.

## Scope

- Every `skos:Concept` in `podcat:PodCategoryScheme`: the three top concepts, every concept beneath them, and the qualifiers.
- `podcat:PodCategoryScheme`'s own `skos:scopeNote` states the shared rules from categories.md's Shared Rules section, one `Name: text` line each, with the "See … in README.md." pointers dropped. Keep it in step when a shared rule changes.
- This skill does **not** add, remove or rename categories. If a concept has no entry in a doc, or a doc has an entry for no concept, report it. That is a coverage gap, not a wording sync.

## Method

1. Run integrity.md's **TTL-14** (`python3` on its script, from the repo root). Each `14b`/`14c` failure names a concept whose ttl text differs from the docs.
2. For each one, rewrite the concept's `skos:definition` and `skos:scopeNote` in `pod-categories.ttl` from its categories.md entry:
   - the summary line becomes `skos:definition "…"@en`;
   - the bullets become `skos:scopeNote """Holds: …\nNot here: …\nRules: …\nNotes: …"""@en`, with only the fields the entry has;
   - `[text](#anchor)` becomes `text`, and backticks are removed.
3. Rerun TTL-14 until it passes.

## Writing an entry

- **Summary**: one sentence of about 20 words or fewer. It says what kind of pod the category is for, with no cross-references and no rules. README shows it after an em dash, with its first letter lowercased.
- **Holds**: the unit one pod holds ("One pod per policy"), and what goes in it.
- **Not here**: what belongs to another category instead, written as `thing → podcat:X` and separated by semicolons. When two categories could take the same pod, each names the other (CLAUDE.md's category rule 3).
- **Rules**: cite a shared rule by its linked name, such as `[Firm pod](#firm-pod)`, and add only what is particular to this category. Don't restate the rule.
- **Notes**: anything else.

## After editing

- Bump `pod-categories.ttl`'s `owl:versionIRI` and `dc:date`. It carries no `owl:versionInfo`.
- Confirm the file parses: `python3 -c "import rdflib; rdflib.Graph().parse('pod-categories.ttl')"`.
- If a personal category changed, regenerate the one-page PDF with the `categories-pdf` skill.
- Report briefly which concepts changed, with a line on each change.
