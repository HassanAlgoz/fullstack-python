"""Wiki storage, Markdown render, wikilinks, reading time, and versions."""

from __future__ import annotations

import html
import re
from datetime import datetime, timezone
from pathlib import Path

from markdown_it import MarkdownIt

CONTENT_DIR = Path(__file__).resolve().parent / "content"
VERSIONS_DIR = CONTENT_DIR / ".versions"
WORDS_PER_MINUTE = 200

WIKILINK_RE = re.compile(
    r"\[\[([^\]|#]+?)(?:#([^\]|]+?))?(?:\|([^\]]+?))?\]\]"
)


def slugify(title: str) -> str:
    """Turn a post title into a filesystem-safe slug."""
    s = title.strip()
    s = re.sub(r"[^\w\s\u0600-\u06FF-]", "", s, flags=re.UNICODE)
    s = re.sub(r"\s+", "-", s).strip("-")
    return s or "post"


def heading_id(text: str) -> str:
    return re.sub(r"\s+", "-", text.strip())


def ensure_dirs() -> None:
    CONTENT_DIR.mkdir(parents=True, exist_ok=True)
    VERSIONS_DIR.mkdir(parents=True, exist_ok=True)


def list_posts() -> list[dict]:
    ensure_dirs()
    posts = []
    for path in sorted(CONTENT_DIR.glob("*.md")):
        title = path.stem
        body = path.read_text(encoding="utf-8")
        posts.append(
            {
                "slug": path.stem,
                "title": title,
                "reading_minutes": reading_time_minutes(body),
            }
        )
    return posts


def post_path(slug: str) -> Path:
    return CONTENT_DIR / f"{slug}.md"


def read_post(slug: str) -> str | None:
    path = post_path(slug)
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")


def write_post(slug: str, body: str, *, save_version: bool = True) -> None:
    ensure_dirs()
    path = post_path(slug)
    if save_version and path.is_file():
        _archive_version(slug, path.read_text(encoding="utf-8"))
    path.write_text(body, encoding="utf-8")


def delete_post(slug: str) -> bool:
    path = post_path(slug)
    if not path.is_file():
        return False
    _archive_version(slug, path.read_text(encoding="utf-8"))
    path.unlink()
    return True


def _archive_version(slug: str, body: str) -> None:
    ensure_dirs()
    stamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    dest_dir = VERSIONS_DIR / slug
    dest_dir.mkdir(parents=True, exist_ok=True)
    (dest_dir / f"{stamp}.md").write_text(body, encoding="utf-8")


def list_versions(slug: str) -> list[str]:
    dest_dir = VERSIONS_DIR / slug
    if not dest_dir.is_dir():
        return []
    return sorted((p.stem for p in dest_dir.glob("*.md")), reverse=True)


def read_version(slug: str, stamp: str) -> str | None:
    path = VERSIONS_DIR / slug / f"{stamp}.md"
    if not path.is_file():
        return None
    return path.read_text(encoding="utf-8")


def restore_version(slug: str, stamp: str) -> bool:
    body = read_version(slug, stamp)
    if body is None:
        return False
    write_post(slug, body, save_version=True)
    return True


def reading_time_minutes(text: str) -> int:
    """Estimate reading time; WORDS_PER_MINUTE = 200 (Arabic whitespace split)."""
    words = [w for w in re.split(r"\s+", text.strip()) if w]
    if not words:
        return 1
    return max(1, len(words) // WORDS_PER_MINUTE)


def existing_slugs() -> set[str]:
    ensure_dirs()
    return {p.stem for p in CONTENT_DIR.glob("*.md")}


def expand_wikilinks(text: str, known: set[str] | None = None) -> str:
    """Replace Obsidian-style [[Page#Heading|Label]] with Markdown links."""
    if known is None:
        known = existing_slugs()

    def repl(match: re.Match[str]) -> str:
        target = match.group(1).strip()
        heading = (match.group(2) or "").strip()
        label = (match.group(3) or "").strip() or (
            f"{target} › {heading}" if heading else target
        )
        if target in known:
            slug = target
        else:
            slug = slugify(target)
        exists = slug in known
        href = f"/posts/{slug}"
        if heading:
            href += f"#{heading_id(heading)}"
        if not exists:
            return (
                f'<a class="wikilink broken" href="{html.escape(href)}">'
                f"{html.escape(label)}</a>"
            )
        return f"[{label}]({href})"

    return WIKILINK_RE.sub(repl, text)


def _make_markdown() -> MarkdownIt:
    md = MarkdownIt("commonmark", {"html": True})

    def heading_open(tokens, idx, options, env):  # noqa: ANN001
        token = tokens[idx]
        level = token.tag[1]
        content = ""
        if idx + 1 < len(tokens) and tokens[idx + 1].type == "inline":
            content = tokens[idx + 1].content
        hid = html.escape(heading_id(content), quote=True)
        return f'<h{level} id="{hid}">'

    md.renderer.rules["heading_open"] = heading_open
    return md


_MD = _make_markdown()


def render_markdown(source: str) -> str:
    expanded = expand_wikilinks(source)
    return _MD.render(expanded)


if __name__ == "__main__":
    import doctest

    doctest.testmod()
