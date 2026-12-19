---
description: Move each statement to the doc it belongs in — universal model/design text out of example.md into README.md, example text out of README.md into example.md — and flag app behavior or Assistant text that belongs in the elepod-app repo
argument-hint: "(no arguments — always reviews README.md and example.md)"
---

Review `README.md` and `example.md` and move every statement that sits in the wrong one of them. Read both in full — a keyword grep finds only the obvious cases. For a long file, read it in chunks, but read all of it.

## What belongs where

| Doc | Holds | Test |
|---|---|---|
| `README.md` | **Theory**: the ontologies and their core data structures — classes, properties, cardinalities, ranges, the design and the reasoning behind it, in the general case. | True of *every* pod / graph / user, and still true if the Alice Walker example were deleted. |
| `example.md` | **The worked example**: Alice Walker's pods, spaces, graphs, and the specific people, organizations, documents and services in them. | Names or depends on a specific example individual, pod, space, organization or graph number. |
| elepod-app (another repo) | **App behavior** — what a user can do and sees, lifecycle, sharing, permissions, naming, search, views — and **the Assistant**, in the general case. | Describes what the *app* or the user's Assistant does, not what the *data model* is. |

`pod-databook.md` (the `.databook.md` format, and what in this repo is scaffolding) is the canonical home for its own subject; this skill does not edit it, but uses it as a move target's existing home (see step 2 of the Method below). Text about app behavior or the Assistant is never moved across repos by this skill: it is flagged (sweep 3), and the user moves it into elepod-app by hand. Private advertising as a whole lives in the separate `elepod-ad-network` repo, handled the same way.

## The three sweeps

### 1. `example.md` → `README.md`

Find every sentence or clause in `example.md` that states a **universal fact about the ontologies, core data structures or design** — a rule that would hold for any pod, not an account of the example. Move it to the `README.md` section that documents that term or mechanism.

- Example (`example.md`, Pod Spaces): *"In the repo, a pod in any space but the default carries a `pod.space` mapping naming the space's id, name, root and subject (see [The `pod` Block](../../pod-databook.md#the-pod-block))."* — a universal statement about every non-default-space pod, not about Alice's pods. It does not belong in `example.md`.
- The typical tells are "every pod …", "a pod in any …", "always", "never", "exactly one", a property's range or cardinality, "in the repo …", or a "why the model is this way" aside, inside a section otherwise telling Alice's story.
- `example.md` may keep a statement about *what the example does*: "Alice's Ginger pods carry `pod.space`" is example text; "a non-default-space pod carries `pod.space`" is not.

### 2. `README.md` → `example.md`

Find every place `README.md` uses the example to carry an explanation: a specific example individual, pod, space, organization, or graph number (`:Alice_Walker`, the Citibank pod, `graph-14`, the Boston Hub Society, Ginger, Paula, …), or a walk-through of the scenario. Move it to `example.md`, into the section that already tells that pod's story.

Then leave `README.md` with the general statement plus, where useful, a one-line pointer: "for a worked X, see `[example.md](example.md#anchor)`". That pointer is all of the example that belongs in `README.md`.

**Standing exception**: prose captioning a diagram embedded in `README.md` (e.g. the Representative Pods section, which names the boxes in `images/representative-pods.png`) stays, per CLAUDE.md's README Coverage section.

### 3. `README.md` → elepod-app (flag only)

Find every sentence in `README.md` that describes **app behavior** stated in app terms ("a member can …", "the app shows …", "when a pod is shared, the app …") rather than the data model, or that describes **the Assistant's behavior** rather than its ontology terms (`s:Assistant`, `s:LLMService`, `s:actsFor`, `s:usesLLM`, `s:hostedBy`, which stay). Do not move or delete it. List it for the user with the elepod-app document and section it belongs in (`app-behavior.md` or `assistant.md`), and say whether README.md needs a shorter model-level statement in its place. A sentence that states what the data records, and only mentions that the app uses it, stays.

## Method

1. Read both files in full and list every candidate: file, line number, the sentence, which sweep it falls under, and its proposed destination (file + section heading). Note borderline cases separately, each with a one-line reason to move or keep.
2. For each move, read the destination section first:
   - **Already stated there** (in the target, or in `pod-databook.md` where `README.md` already links to it): just delete the source copy — don't duplicate. If the source sentence was the only path a reader had to that fact, leave a link to where it now lives.
   - **Not stated there**: add it in the destination's own voice — general and present-tense in `README.md`, about Alice's pods in `example.md` — merging into an existing paragraph rather than appending a stray sentence. A scaffolding-format fact (YAML keys like `pod.space`) goes into `README.md` as a short statement linking to `pod-databook.md` for the detail, unless `README.md` already links there for it.
3. Repair the source: delete the clause, and if that leaves a gap, close it so the paragraph still reads naturally — in `example.md`, an example-specific sentence ("Alice's pods for Ginger carry …") may replace a universal one when the paragraph needs it.
4. Keep every link, anchor, backticked term, and the prefix conventions in CLAUDE.md's README Coverage section (`p:`, `pod:`, `podcat:`, `s:`, `v:`, `idoc:`, …) intact. Use US English. Describe only the current design — no history (see `/remove-history`). Use the terminology in CLAUDE.md's "Terminology going forward" (pods, tags, views, spaces — never folders, categories as containers, or nesting) and its "Secret vs. private" definitions. `README.md` never links up into elepod-app beyond its one pointer at the index.
5. When a moved sentence was the target of a cross-reference (an anchor in README.md ↔ example.md ↔ pod-databook.md), check the referring sentence still points somewhere that says it, and update the link if the text moved sections.
6. Run integrity.md's FS checks that read these docs (cross-references, anchors, secret/private wording) and report any failures.
7. Report back, grouped by sweep: each move as `source file:line → destination file § section`, the before text, and whether it was moved, merged into existing text, or deleted as a duplicate; then the sweep 3 list for elepod-app. Then list the borderline cases you left alone and why. Do not commit unless asked.
