# 003 Personal wiki with overlapping sub-wikis

Status: done 2026-11-29 (replaces the nested-folder plan of 2026-11-24). Built with `tools/wikis.py` and three Bases views; see Outcome.

## Goal

One global personal wiki holding every page, with three sub-wikis that overlap:

- **Classes**: ECE 270, 311 and 438, ME 697 and ME 539.
- **ML**: ML papers, methods and the concepts they rely on.
- **Bilionis lab**: papers with Ilias Bilionis as an author, the ME 697 and ME 539 examples, the reading group.

A page can be in several sub-wikis. ME 697 pages are in all three.

Each sub-wiki has its own index, graph and search, so it can be used on its own.

## Why not folders

A file sits in one folder, so folders cannot express overlap. Nested folders (the old plan) gave lab ⊂ ML, but ME 697 would have to be both a class and lab, and Fourier transform both a class and ML.

Separate vaults stay ruled out: Obsidian cannot link across vaults, and about 810 links run between lab and ML pages.

## Layout

No pages move. Membership is a frontmatter list:

```
wikis: [classes, ml, lab]
```

A page with no `wikis` key is in the personal wiki only. Every page is in the personal wiki.

Per sub-wiki:

| Sub-wiki | Index | Graph and search filter |
|---|---|---|
| Personal | `wiki/meta/index.md` | none |
| Classes | `wiki/meta/index-classes.md` | `[wikis:classes]` |
| ML | `wiki/meta/index-ml.md` | `[wikis:ml]` |
| Lab | `wiki/meta/index-lab.md` | `[wikis:lab]` |

- `make` regenerates the three sub-wiki indexes from the `wikis` key, grouped by `area` and `type`.
- One saved Obsidian workspace per sub-wiki opens its index and a graph with its filter. The core Workspaces plugin switches in one click.
- Obsidian's graph and search accept property filters such as `[wikis:ml]`, and the Bases core plugin can list a sub-wiki as a table **[unverified]**: check both in the user's Obsidian version before relying on them.

## Membership rules

- **Classes**: `area` is `em`, `dsp`, `digital`, `me697` or `me539`, or `source-ref` cites an ECE, ME 697 or ME 539 course.
- **Lab**: papers, tables, books and courses only. Concept pages such as ELBO or SGLD are not lab, even when a lab paper is their source.
  - Papers with any lab author, matched on `authors` or `source-ref`: Ilias Bilionis, Motahareh Mirfarah, Alexander Alberts, Alana Lund, Maxwell Bolt, Anubhav Dey, Abhishek Singh, Atharva Hans. Today that gives 19 papers.
  - Match Anubhav Dey by full name, because Neel Dey (Group equivariant GANs, Dey 2021) is someone else.
  - `wiki/examples/`, including `Examples catalogue` and `Lab evaluation metrics` (115 pages).
  - Bilionis's courses and books: pages with `area` `me697` or `me539` (20), and pages from his SciML course books once they are ingested (`text_books/Machine Learning & Statistics/intro-to-scientific-machine-learning/` and `advanced-scientific-machine-learning/`).
- **ML**:
  - `area` is `ml`, `bayesian`, `gp`, `ift`, `operators`, `physics-informed`, `symmetry`, `dsl`, `stochastic`, `me697`, `me539` or `habitats`;
  - every lab page;
  - any page an ML page links to (Fourier transform, Convolution, PCA, SVD, ...).

## Measured on 2026-11-29

553 pages outside `authors/` and `meta/`. A first heuristic pass gives:

| Set | Pages |
|---|---|
| Classes | 219 |
| ML (core areas plus lab) | 446 |
| ML, extra pages ML links to | 26 (17 math, 7 dsp, 2 em) |
| Lab | 154 (19 papers, 115 examples, 20 course pages) |
| Classes ∩ ML | 167 |
| Personal only | 29 (28 math, 1 daily note) |

Some paper pages, such as Bolt 2026 and Alberts 2025, have no `authors` key, so `tools/wikis.py` must read `source-ref` too.

Almost everything is ML. The personal wiki on its own adds only 29 math pages.

## Tooling

- `tools/wikis.py`: computes membership from the rules, prints a table (page, area, proposed wikis, current wikis), and writes `wikis:` only with `--write`.
- `tools/refs.py` and `tools/authors.py` need no change, because no pages move.
- `CLAUDE.md`:
  - the `wikis` key in the page schema;
  - the ingest step that sets `wikis` on each new page;
  - `make` regenerates the sub-wiki indexes.

## Procedure

1. Run `tools/wikis.py` in dry-run mode. The user reviews the lab column and any borderline ML pages.
2. Write `wikis:` into the frontmatter in one commit. That commit touches frontmatter only.
3. Generate the three sub-wiki indexes. Create the three workspaces.
4. Check:
   - each page's body is unchanged (`git diff` shows frontmatter only);
   - `make` and `make test` pass;
   - each workspace's graph shows the expected page count.
5. Update `CLAUDE.md` and the log. Commit. Push only on request.

## Open questions

- No wiki page has Anubhav Dey as an author yet.
- Should `area: math` pages that only class pages link to go in classes? Default: no.

## Outcome (2026-11-29)

- `tools/wikis.py --write` tagged 525 pages: classes 219, ml 480, lab 178. 27 pages are personal-only: the linear-optimisation pages, which no ML page links to.
- Lab is 19 papers, the 115 example pages, and the ME 697 / ME 539 course pages (44).
- `make` runs `make wikis` first, so new pages get tagged at ingest. Rules live in the script, not by hand.
- Sub-wiki indexes are Obsidian Bases views instead of generated Markdown (the Bases core plugin is already on): `wiki/meta/Classes wiki.base`, `ML wiki.base`, `Lab wiki.base`, linked from `index.md`. Workspaces were skipped, because the plugin is off and the views cover the use.
- Graph: type `[wikis:lab]` into the graph filter. Whether that matches an item inside a list property is **[unverified]**.
