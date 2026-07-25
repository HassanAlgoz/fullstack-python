#!/usr/bin/env python3
"""Convert lesson Markdown files into Typst slide decks (house style)."""

from __future__ import annotations

import argparse
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LESSONS = ROOT / "lessons"
SLIDES = ROOT / "slides"

PREAMBLE = '''#import "/template/slides-preamble.typ": lesson-deck

#show: lesson-deck.with(
  title: [{title}],
  subtitle: [ورشة بايثون الشاملة],
  institution: none,
  author: none,
)

'''

CAPTION_RE = re.compile(r"^صورة:\s*(.+)$")
ASSET_RE = re.compile(r"\.\./assets/")
STRONG_RE = re.compile(r"#strong\[([^\]]+)\]")
EMPH_RE = re.compile(r"#emph\[([^\]]+)\]")
FIGURE_IMAGE_RE = re.compile(
    r'#figure\(\[#image\("([^"]+)"\)\],\s*caption:\s*\[\s*(.*?)\s*\]\s*\)',
    re.DOTALL,
)
HR_RE = re.compile(r"^#horizontalrule\s*$", re.MULTILINE)
FENCE_RE = re.compile(r"```(\w*)\n(.*?)```", re.DOTALL)


def protect_fences(md: str) -> tuple[str, list[str]]:
    """Replace fenced code with placeholders so heading logic ignores them."""
    fences: list[str] = []

    def repl(m: re.Match[str]) -> str:
        fences.append(m.group(0))
        return f"\n\n<<<FENCE{len(fences) - 1}>>>\n\n"

    return FENCE_RE.sub(repl, md), fences


def restore_fences(md: str, fences: list[str]) -> str:
    for i, fence in enumerate(fences):
        md = md.replace(f"<<<FENCE{i}>>>", fence)
    return md


def pandoc_to_typst(md: str) -> str:
    result = subprocess.run(
        ["pandoc", "-f", "markdown", "-t", "typst"],
        input=md,
        text=True,
        capture_output=True,
        check=True,
    )
    return result.stdout


def normalize_markdown_lists(md: str) -> str:
    """Help pandoc parse numbered lists after Arabic colon lines."""
    lines = md.splitlines()
    result: list[str] = []
    in_fence = False
    for i, line in enumerate(lines):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            result.append(line)
            continue
        if in_fence:
            result.append(line)
            continue
        line = re.sub(r"^\t+", lambda m: "   " * len(m.group(0)), line)
        if re.search(r":\s+\d+\.\s", line) and not re.match(r"^\d+\.", line.lstrip()):
            line = re.sub(r"(:)\s+(\d+\.\s)", r"\1\n\n\2", line)
            result.extend(line.split("\n"))
            continue
        result.append(line)
        if i + 1 < len(lines):
            next_line = re.sub(r"^\t+", lambda m: "   " * len(m.group(0)), lines[i + 1])
            if (
                line.strip().endswith(":")
                and re.match(r"^\s*\d+\.\s", next_line)
                and (not result or result[-1].strip() != "")
            ):
                result.append("")
    return "\n".join(result)


def strip_md_fences_for_chunk(md: str) -> tuple[str, list[tuple[str, str]]]:
    fences: list[tuple[str, str]] = []

    def repl(m: re.Match[str]) -> str:
        lang = m.group(1) or ""
        code = m.group(2)
        idx = len(fences)
        fences.append((lang, code))
        return f"\n\nCODEBLOCK{idx}PLACEHOLDER\n\n"

    return FENCE_RE.sub(repl, md), fences


def restore_code_blocks(typ: str, fences: list[tuple[str, str]]) -> str:
    for i, (lang, code) in enumerate(fences):
        code = code.rstrip("\n")
        block = f"```{lang}\n{code}\n```" if lang else f"```\n{code}\n```"
        typ = typ.replace(f"CODEBLOCK{i}PLACEHOLDER", block)
    return typ


def absorb_caption_lines(md: str) -> str:
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    in_fence = False
    while i < len(lines):
        line = lines[i]
        if line.strip().startswith("```"):
            in_fence = not in_fence
            out.append(line)
            i += 1
            continue
        if in_fence:
            out.append(line)
            i += 1
            continue
        img = re.match(r"^!\[([^\]]*)\]\(([^)]+)\)\s*$", line)
        if img:
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j < len(lines):
                cap = CAPTION_RE.match(lines[j].strip())
                if cap:
                    alt = img.group(1) or cap.group(1)
                    out.append(f"![{alt}]({img.group(2)})")
                    i = j + 1
                    continue
        out.append(line)
        i += 1
    return "\n".join(out)


def prepare_markdown(md: str) -> str:
    """Normalize lesson markdown before sectioning/pandoc."""
    md = absorb_caption_lines(md)
    protected, fences = protect_fences(md)
    lines = protected.splitlines()
    seen_h1 = False
    out: list[str] = []
    for line in lines:
        if re.match(r"^#\s+", line) and not line.startswith("##"):
            if seen_h1:
                out.append("#" + line)  # # x → ## x
                continue
            seen_h1 = True
        out.append(line)
    protected = "\n".join(out)
    protected = re.sub(r"^####\s+", "### ", protected, flags=re.MULTILINE)
    return restore_fences(protected, fences)


def postprocess_typst(typ: str) -> str:
    typ = ASSET_RE.sub("/assets/", typ)
    typ = STRONG_RE.sub(lambda m: f"#strong[{m.group(1)}]", typ)
    typ = EMPH_RE.sub(r"#emph[\1]", typ)
    typ = HR_RE.sub("#pagebreak()", typ)

    # Drop pandoc heading labels outside code fences only (keep HTML in ``` blocks)
    lines_out: list[str] = []
    in_fence = False
    for line in typ.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            lines_out.append(line)
            continue
        if not in_fence and re.match(r"^<[^>\n]+>\s*$", line):
            continue
        lines_out.append(line)
    typ = "\n".join(lines_out)

    def fix_figure(m: re.Match[str]) -> str:
        path = m.group(1).replace("../assets/", "/assets/")
        if not path.startswith("/"):
            path = "/" + path.lstrip("./")
        caption = m.group(2).strip()
        return (
            f"#figure(\n"
            f'  image("{path}", width: 55%),\n'
            f"  caption: [{caption}]\n"
            f")"
        )

    typ = FIGURE_IMAGE_RE.sub(fix_figure, typ)
    # Bare #image("...") → centered with width (skip ones that already have width)
    typ = re.sub(
        r'#image\("(/assets/[^"]+)"\)(?!\s*,)',
        lambda m: f'#align(center)[#image("{m.group(1)}", width: 55%)]',
        typ,
    )
    typ = re.sub(
        r"#align\(center\)\[#align\(center\)\[(#image\([^]]+\))\]\]",
        r"#align(center)[\1]",
        typ,
    )
    # Join #strong[...] split across a newline by pandoc wrapping
    typ = re.sub(
        r"#strong\[([^\]\n]+)\n\s*([^\]]+)\]",
        r"#strong[\1 \2]",
        typ,
    )
    typ = re.sub(r"\n{3,}", "\n\n", typ)
    return typ.strip() + "\n"


def split_on_pattern(text: str, pattern: str) -> list[str]:
    """Split text on regex pattern, ignoring matches inside fence placeholders."""
    return re.split(pattern, text, flags=re.MULTILINE)


def split_sections(md: str) -> tuple[str, list[tuple[str, str, list[tuple[str, str]]]]]:
    """
    Returns (title, sections) where each section is
    (h2_title, h2_body_before_h3, [(h3_title, h3_body), ...]).
    """
    protected, fences = protect_fences(md.strip())
    title_m = re.match(r"^#\s+(.+)\n", protected)
    title = title_m.group(1).strip() if title_m else "درس"
    body = protected[title_m.end() :] if title_m else protected

    parts = split_on_pattern(body, r"^##\s+(.+)$")
    preamble = parts[0].strip()
    sections: list[tuple[str, str, list[tuple[str, str]]]] = []

    def unfence(s: str) -> str:
        return restore_fences(s, fences).strip()

    if preamble:
        for chunk in split_on_pattern(preamble, r"^---\s*$"):
            chunk = chunk.strip()
            if chunk:
                sections.append(("مقدمة", unfence(chunk), []))

    i = 1
    while i < len(parts):
        h2 = parts[i].strip()
        content = parts[i + 1] if i + 1 < len(parts) else ""
        hr_chunks = split_on_pattern(content, r"^---\s*$")
        primary = hr_chunks[0].strip() if hr_chunks else ""
        follow_ons = [c.strip() for c in hr_chunks[1:] if c.strip()]

        def parse_h3s(chunk: str) -> tuple[str, list[tuple[str, str]]]:
            subparts = split_on_pattern(chunk, r"^###\s+(.+)$")
            before = unfence(subparts[0])
            h3s: list[tuple[str, str]] = []
            j = 1
            while j < len(subparts):
                h3 = subparts[j].strip()
                h3_body = unfence(subparts[j + 1]) if j + 1 < len(subparts) else ""
                h3s.append((h3, h3_body))
                j += 2
            return before, h3s

        before, h3s = parse_h3s(primary)
        sections.append((unfence(h2) if "<<<FENCE" in h2 else h2, before, h3s))

        for follow in follow_ons:
            fb, fh3s = parse_h3s(follow)
            # Heuristic titles for post-HR prose
            title_guess = "تمهيد"
            if fb.startswith("وإليك مرجع") or "MDN" in fb or "مراجع" in fb[:80]:
                title_guess = "مراجع"
            sections.append((title_guess, fb, fh3s))

        i += 2

    return unfence(title) if "<<<FENCE" in title else title, sections


def md_chunk_to_typ(md: str) -> str:
    if not md.strip():
        return ""
    md = normalize_markdown_lists(md)
    stripped, fences = strip_md_fences_for_chunk(md)
    typ = pandoc_to_typst(stripped)
    typ = restore_code_blocks(typ, fences)
    typ = postprocess_typst(typ)
    return typ.strip()


def convert_lesson(md_path: Path, out_path: Path) -> None:
    raw = prepare_markdown(md_path.read_text(encoding="utf-8"))
    title, sections = split_sections(raw)

    title_clean = re.sub(r"\*\*([^*]+)\*\*", r"\1", title)
    title_clean = re.sub(r"\*([^*]+)\*", r"\1", title_clean)
    title_attr = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", title_clean)

    pieces: list[str] = [PREAMBLE.format(title=title_attr)]

    for h2, before, h3s in sections:
        if "](" in h2 or "**" in h2 or "*" in h2 or "`" in h2:
            # Keep links in headings via light conversion
            h2_typ = md_chunk_to_typ(h2).strip()
            # md_chunk may wrap; take first line-ish
            h2_typ = re.sub(r"\n+", " ", h2_typ).strip()
        else:
            h2_typ = re.sub(r"\*\*([^*]+)\*\*", r"#strong[\1]", h2)

        pieces.append(f"= {h2_typ}\n")

        if before:
            body = md_chunk_to_typ(before)
            if body:
                pieces.append("== نبذة\n")
                pieces.append(body)
                pieces.append("")

        for h3, h3_body in h3s:
            h3_typ = re.sub(r"\*\*([^*]+)\*\*", r"#strong[\1]", h3)
            pieces.append(f"== {h3_typ}\n")
            if h3_body:
                body = md_chunk_to_typ(h3_body)
                if body:
                    pieces.append(body)
                    pieces.append("")

    text = "\n".join(pieces)
    text = re.sub(r"\n{3,}", "\n\n", text)
    text = re.sub(r"(= .+\n)\n#pagebreak\(\)\n", r"\1\n", text)
    out_path.write_text(text, encoding="utf-8")
    print(f"wrote {out_path.relative_to(ROOT)}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "lessons",
        nargs="*",
        help="Lesson numbers or stems, e.g. 13 14 or 13_client-server_architecture",
    )
    args = parser.parse_args()

    if args.lessons:
        targets: list[Path] = []
        for item in args.lessons:
            if item.isdigit():
                targets.extend(sorted(LESSONS.glob(f"{int(item):02d}_*.md")))
            else:
                p = LESSONS / (item if item.endswith(".md") else f"{item}.md")
                targets.append(p)
    else:
        targets = sorted(LESSONS.glob("[0-9][0-9]_*.md"))

    for md_path in targets:
        if not md_path.exists():
            print(f"skip missing {md_path}")
            continue
        convert_lesson(md_path, SLIDES / f"{md_path.stem}.typ")


if __name__ == "__main__":
    main()
