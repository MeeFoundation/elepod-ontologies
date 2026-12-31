---
description: Regenerate the one-page PDF of the Personal category tree from categories.md, after a personal category is added, removed, renamed, moved or reworded
---

Regenerate the printable one-page PDF of the Personal category tree: every category beneath `podcat:Person`, with its one-sentence summary, on one US Letter landscape page, with the date these categories last changed in tiny type in the upper right corner. It is `personal-categories.pdf` in the repo root, and is kept in git.

`helpers/categories-pdf.py` builds it from the outline that opens `categories.md`'s Personal Categories section. **categories.md is authoritative**: never edit the PDF, or change wording in the script, to alter what a category says. The Organizational, Pet and Qualifier categories are not in it.

## Method

1. If the categories have just changed, run integrity.md's **TTL-14** first, so that the PDF is not made from an outline that disagrees with README.md or `pod-categories.ttl`. Report any failure before going on; the `sync-category-docs` skill fixes a `.ttl` that has fallen behind.
2. From the repo root, run `python3 helpers/categories-pdf.py`. It writes `personal-categories.pdf` in the repo root, replacing the previous one; pass another path as its argument if the user names one. It needs Google Chrome.
3. Look at the PDF. The script checks that every category is there once, at its level, and that there is one page; it cannot judge the look. Check that nothing is clipped or overlapping and that the columns are reasonably even. To render it as an image: `sips -s format png -Z 2200 <pdf> --out <scratch>.png`.
4. Report the path, the number of categories and areas, the type size and the date the script prints.

## When it fails

The script exits 1 and leaves the previous PDF alone.

- **Cannot parse, unexpected nesting, or Markdown inside a summary**: the outline line it names breaks the outline's format. Fix the line in categories.md, and its copy in README.md's tree.
- **Does not fit at 6.5 points**: the tree has outgrown the page. Never drop or shorten a category to make it fit. Tell the user, and offer to tighten the spacing in the script's `PAGE` styles or move to a larger sheet.

## Committing it

Commit the PDF together with the category change it shows. Its date comes from git: the commit that last changed the outline's names, summaries or order, or today while that change is uncommitted. If the change is committed on a later day than the PDF was made, run the script again and commit the new PDF.
