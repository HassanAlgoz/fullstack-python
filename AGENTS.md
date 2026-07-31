# Diagrams & assets

Embed [D2](https://d2lang.com/) **inline** in `.qmd` lessons as a `` ```d2 `` code block. Quarto’s `diagram` filter (`pandoc-ext/diagram`, listed in `_quarto.yml`) renders it at preview/render time. Do **not** create separate `.d2` files or pre-render images into `assets/` for diagrams you author.

## Layout

```
modules/<area>/
  *.qmd     # lessons; D2 lives inline here
  assets/   # screenshots and other non-generated images only
diagrams/   # orphan / sample .d2 only (not the lesson workflow)
```

Put a screenshot or other static asset under a module unless it is used by two or more modules. Shared material stays at the repo-root `assets/` (and orphan samples under root `diagrams/`).

## D2 in Quarto

### Prerequisite

The filter shells out to `d2` on `PATH`. If missing:

```bash
curl -fsSL https://d2lang.com/install.sh | sh -s --
d2 version
```

Project wiring (already set): `_quarto.yml` has `filters: [diagram]` and the extension under `_extensions/pandoc-ext/diagram/`.

### How to embed a diagram

Use a fenced block with class `d2` (or `{.d2}`). **Do not** use `{d2}` — that is Quarto’s executable-cell syntax and the filter will not see it.

Options use D2’s line-comment + pipe form (`#| …`):

````markdown
```d2
#| fig-cap: "Frontend and backend."
#| fig-align: center

direction: right
User -> Frontend.UI: Interaction
Frontend: {
  UI -> Client
}
Backend: {
  Server -> Database: Reads/Writes
}
Frontend.Client -> Backend.Server: HTTP
```
````

Useful options: `fig-cap`, `fig-align`, `label` (e.g. `fig-fullstack`). Engine-specific: `#| opt-layout: elk` (or `dagre`). See [pandoc-ext/diagram](https://github.com/pandoc-ext/diagram) and [D2 docs](https://d2lang.com/).

### Screenshots and other images

```markdown
![Caption text here.](assets/my_screenshot.png){fig-align="center"}
```

### Lesson front matter

Use `format: revealjs` for slide decks and `format: html` for long-form lessons. Set `lang: ar` and `dir: rtl` on Arabic module files.

### Workflow

1. Write the diagram inline in `modules/<area>/<lesson>.qmd` inside `` ```d2 `` … `` ``` ``.
2. Preview or render: `quarto preview .` or `quarto render modules/<area>/<lesson>.qmd`.
3. Confirm the slide/page shows the generated figure (not a raw code block).
