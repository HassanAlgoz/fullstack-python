When asked to draw diagrams use PlantUML syntax and place them in the module’s `diagrams/` folder, then generate PNGs into that module’s `assets/` folder, and refer to them from the lesson with a same-module relative path.

## Layout

```
modules/<area>/
  *.qmd
  assets/       # images used by this module’s lessons
  diagrams/     # PlantUML sources for this module (optional)
diagrams/       # shared/orphan samples only (examples/, singleton_*)
```

Put an asset or diagram under a module unless it is used by two or more modules. Shared material stays at the repo-root `assets/` / `diagrams/` (currently only orphan samples under `diagrams/`).

## PlantUML rendering cookbook

### Prerequisites already on this machine
- Java 21 (openjdk)
- Graphviz (dot 2.43)
- PlantUML jar cached at `/tmp/plantuml.jar`. If missing, re-download:
  ```
  curl -L -o /tmp/plantuml.jar https://github.com/plantuml/plantuml/releases/latest/download/plantuml.jar
  ```

### How to render diagrams into a module’s `assets/`

Run from the **repo root**:

```bash
java -jar /tmp/plantuml.jar -tpng -o ../assets modules/<area>/diagrams/<name>.puml
```

The `-o ../assets` is **relative to each input file’s directory** (`modules/<area>/diagrams/`), so it resolves to `modules/<area>/assets/`.

### Naming gotcha

If the `@startuml` / `@startmindmap` directive includes a quoted title like `@startuml "My Title"`, PlantUML uses that title as the output filename (spaces and all). To get predictable filenames that match the `.puml` source:

```
@startuml my_diagram_name      ← good: output is my_diagram_name.png
@startuml "My Diagram Name"    ← bad: output is "My Diagram Name.png"
```

Use the bare identifier form and add a separate `title ...` line if you want a rendered title inside the image.

### Referencing from Quarto modules

From any file under `modules/<area>/`, reference that module’s assets with a same-folder-relative path:

```markdown
![Caption text here.](assets/my_diagram.png){fig-align="center"}
```

Use `format: revealjs` for slide decks and `format: html` for long-form lessons. Set `lang: ar` and `dir: rtl` on Arabic module files.

### Quick full workflow summary

1. Create `modules/<area>/diagrams/foo.puml` (use `@startuml foo` or `@startmindmap foo`).
2. Render: `java -jar /tmp/plantuml.jar -tpng -o ../assets modules/<area>/diagrams/foo.puml`
3. Verify: `ls modules/<area>/assets/foo.png`
4. Reference in module: `![...](assets/foo.png)`
5. Render check: `quarto render modules/<area>/<deck>.qmd`
