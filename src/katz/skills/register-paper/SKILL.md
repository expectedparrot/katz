---
name: register-paper
description: Prepare a PDF, LaTeX or Markdown manuscript and register the inspected Markdown in a new or existing Git workspace.
---

# Register a paper

Run `katz guide` and `katz next`. Confirm the intended source when several
manuscripts or revisions are plausible. Check the existing registration with
`katz paper status` before starting another one.

For a standalone paper, `katz workspace new NAME --from SOURCE` prepares,
commits, registers and maps the manuscript in `papers/NAME`. Enter the
returned directory. Compare the prepared text with its source before review.
Use `--canonical` for already prepared Markdown.

In a paper repository run `katz init`. Use the committed Markdown directly
when appropriate. For PDF or LaTeX, prepare a canonical derivative first.
Use the main TeX file containing the document environment. Check that
`paper2md` is installed for PDF extraction.

```bash
katz paper prepare writeup/main.tex --output paper/manuscript.md
katz ventilate paper/manuscript.md --output-path paper/ventilated.md
```

For a PDF substitute its path in the first command. Inspect expanded inputs,
reading order, prose boundaries, citations, equations, figures and tables.
Resolve losses before proceeding. Preserve source, assets, sidecars and the
canonical Markdown. Commit the inspected bundle before registration.
Leave unrelated files alone.

```bash
katz paper register --canonical paper/ventilated.md \
  --source-format latex --source-root writeup/main.tex
katz paper status
katz next
```

Use the actual source format and paths. Check that the checksum is valid
and read the returned version directory. If the workspace already has a
legacy ledger, Katz reuses it. Never overwrite a registered manuscript.
