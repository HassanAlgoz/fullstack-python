When asked to draw diagrams use PlantUML syntax and place them in diagrams/*.puml , then generate the output in the corresponding assets folder of the lesson, and then refer to them in the lesson.

## PlantUML rendering cookbook

### Prerequisites already on this machine
- Java 21 (openjdk)
- Graphviz (dot 2.43)
- PlantUML jar cached at `/tmp/plantuml.jar`. If missing, re-download:
  ```
  curl -L -o /tmp/plantuml.jar https://github.com/plantuml/plantuml/releases/latest/download/plantuml.jar
  ```

### How to render diagrams into `assets/`

Run from the **repo root**:

```bash
java -jar /tmp/plantuml.jar -tpng -o ../assets diagrams/<name>.puml
```

The `-o ../assets` is **relative to each input file's directory** (`diagrams/`), so it resolves to `assets/` at the repo root.

### Naming gotcha

If the `@startuml` / `@startmindmap` directive includes a quoted title like `@startuml "My Title"`, PlantUML uses that title as the output filename (spaces and all). To get predictable filenames that match the `.puml` source:

```
@startuml my_diagram_name      ← good: output is my_diagram_name.png
@startuml "My Diagram Name"    ← bad: output is "My Diagram Name.png"
```

Use the bare identifier form and add a separate `title ...` line if you want a rendered title inside the image.

### Referencing from Typst slides

Images referenced with an absolute path like `/assets/foo.png` require Typst to be compiled with `--root` pointing to the repo root:

```bash
typst compile --root /home/halgoz/code/authoring/fullstack-python-book slides/00_intro.typ out.pdf
```

Inside the `.typ` file use:

```typst
#figure(
  image("/assets/my_diagram.png", height: 78%),
  caption: [Caption text here.]
)
```

### Quick full workflow summary

1. Create `diagrams/foo.puml` (use `@startuml foo` or `@startmindmap foo`).
2. Render: `java -jar /tmp/plantuml.jar -tpng -o ../assets diagrams/foo.puml`
3. Verify: `ls assets/foo.png`
4. Reference in slide: `image("/assets/foo.png", height: 78%)`
5. Compile check: `typst compile --root <repo-root> slides/<deck>.typ /tmp/out.pdf`
