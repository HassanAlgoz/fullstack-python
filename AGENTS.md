When asked to draw diagrams, embed PlantUML **directly in the `.qmd` lesson** as a `` ```plantuml `` code block. Quarto’s `diagram` filter (`pandoc-ext/diagram`, listed in `_quarto.yml`) renders it at preview/render time. Do **not** create separate `.puml` files or pre-render PNGs into `assets/` for diagrams you author.

## Layout

```
modules/<area>/
  *.qmd          # lessons; PlantUML lives inline here
  assets/        # screenshots and other non-generated images only
diagrams/        # orphan / sample .puml only (not the lesson workflow)
```

Put a screenshot or other static asset under a module unless it is used by two or more modules. Shared material stays at the repo-root `assets/` (and orphan samples under root `diagrams/`).

## PlantUML in Quarto

### Prerequisites already on this machine
- Java 21 (openjdk)
- Graphviz (dot 2.43)
- PlantUML jar at `~/.local/share/plantuml/plantuml.jar`, with a `plantuml` launcher on `PATH` (`~/.local/bin/plantuml`). The filter shells out to `plantuml`. If missing:
  ```bash
  mkdir -p ~/.local/share/plantuml ~/.local/bin
  curl -L -o ~/.local/share/plantuml/plantuml.jar \
    https://github.com/plantuml/plantuml/releases/latest/download/plantuml.jar
  printf '%s\n' '#!/usr/bin/env bash' \
    'exec java -jar "${HOME}/.local/share/plantuml/plantuml.jar" "$@"' \
    > ~/.local/bin/plantuml
  chmod +x ~/.local/bin/plantuml
  ```

Project wiring (already set): `_quarto.yml` has `filters: [diagram]` and the extension under `_extensions/pandoc-ext/diagram/`.

### How to embed a diagram

Use a fenced block with class `plantuml` (or `{.plantuml}`). **Do not** use `{plantuml}` — that is Quarto’s executable-cell syntax and the filter will not see it.

Options use PlantUML’s line-comment + pipe form (`'| …`):

````markdown
```plantuml
'| fig-cap: "Frontend and backend."
'| fig-align: center

@startuml
left to right direction
actor User
rectangle Frontend {
  rectangle UI
  rectangle Client
}
rectangle Backend {
  rectangle Server
  database Database
}
User --> UI
UI --> Client
Client --> Server
Server --> Database : Reads/Writes
@enduml
```
````

Useful options: `fig-cap`, `fig-align`, `label` (e.g. `fig-fullstack`). See [pandoc-ext/diagram](https://github.com/pandoc-ext/diagram).

Prefer bare `@startuml` / `@enduml` (no quoted diagram title in the directive). Put a visible title with a separate `title ...` line if needed.

### Screenshots and other images

For non-diagram images (UI screenshots, photos), keep using module `assets/` and a normal image reference:

```markdown
![Caption text here.](assets/my_screenshot.png){fig-align="center"}
```

### Lesson front matter

Use `format: revealjs` for slide decks and `format: html` for long-form lessons. Set `lang: ar` and `dir: rtl` on Arabic module files.

### Quick workflow summary

1. Write the diagram inline in `modules/<area>/<lesson>.qmd` inside `` ```plantuml `` … `` ``` ``.
2. Preview or render: `quarto preview .` or `quarto render modules/<area>/<lesson>.qmd`.
3. Confirm the slide/page shows the generated figure (not a raw code block).
