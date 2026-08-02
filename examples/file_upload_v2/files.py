"""Helpers for listing, classifying, filtering, and totaling uploaded files."""

from __future__ import annotations

import mimetypes
from pathlib import Path

TYPE_ALL = "all"
TYPE_IMAGE = "image"
TYPE_AUDIO = "audio"
TYPE_TEXT = "text"
TYPE_OTHER = "other"

FILE_TYPES = (TYPE_IMAGE, TYPE_AUDIO, TYPE_TEXT, TYPE_OTHER)


def human_size(num_bytes: int) -> str:
    """Format a byte count for display.

    >>> human_size(0)
    '0 B'
    >>> human_size(1536)
    '1.5 KB'
    """
    if num_bytes < 1024:
        return f"{num_bytes} B"
    value = float(num_bytes)
    for unit in ("KB", "MB", "GB", "TB"):
        value /= 1024.0
        if value < 1024.0:
            return f"{value:.1f} {unit}"
    return f"{value:.1f} PB"


def classify_type(mime: str | None, name: str) -> str:
    """Map a MIME type / extension to image, audio, text, or other."""
    if mime:
        if mime.startswith("image/"):
            return TYPE_IMAGE
        if mime.startswith("audio/"):
            return TYPE_AUDIO
        if mime.startswith("text/") or mime in (
            "application/json",
            "application/xml",
            "application/javascript",
        ):
            return TYPE_TEXT

    suffix = Path(name).suffix.lower()
    if suffix in {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".bmp", ".ico"}:
        return TYPE_IMAGE
    if suffix in {".mp3", ".wav", ".ogg", ".flac", ".m4a", ".aac"}:
        return TYPE_AUDIO
    if suffix in {".txt", ".md", ".csv", ".json", ".xml", ".html", ".htm", ".css", ".js", ".py"}:
        return TYPE_TEXT
    return TYPE_OTHER


def list_files(upload_dir: Path) -> list[dict]:
    """Return file records for every regular file in upload_dir."""
    upload_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict] = []
    for path in upload_dir.iterdir():
        if not path.is_file() or path.name.startswith("."):
            continue
        mime, _ = mimetypes.guess_type(path.name)
        size = path.stat().st_size
        file_type = classify_type(mime, path.name)
        records.append(
            {
                "name": path.name,
                "size": size,
                "size_label": human_size(size),
                "mime": mime or "—",
                "type": file_type,
                "url": f"/uploads/{path.name}",
            }
        )
    return records


def filter_files(files: list[dict], file_type: str) -> list[dict]:
    if file_type == TYPE_ALL or not file_type:
        return list(files)
    return [f for f in files if f["type"] == file_type]


def sort_files(files: list[dict], order: str = "asc") -> list[dict]:
    reverse = order == "desc"
    return sorted(files, key=lambda f: (f["size"], f["name"]), reverse=reverse)


def totals(files: list[dict]) -> dict:
    """Aggregate count and size; also count per type."""
    by_type = {t: 0 for t in FILE_TYPES}
    total_size = 0
    for f in files:
        total_size += f["size"]
        by_type[f["type"]] = by_type.get(f["type"], 0) + 1
    return {
        "count": len(files),
        "size": total_size,
        "size_label": human_size(total_size),
        "by_type": by_type,
    }


def selected_totals(files: list[dict], selected_names: list[str]) -> dict:
    """Totals for the intersection of selected names and known files."""
    wanted = set(selected_names)
    chosen = [f for f in files if f["name"] in wanted]
    return totals(chosen)


def safe_delete(upload_dir: Path, names: list[str]) -> list[str]:
    """Delete basenames that resolve inside upload_dir. Returns deleted names."""
    deleted: list[str] = []
    upload_dir = upload_dir.resolve()
    for raw in names:
        name = Path(raw).name
        if not name or name.startswith("."):
            continue
        path = (upload_dir / name).resolve()
        if path.parent != upload_dir or not path.is_file():
            continue
        path.unlink()
        deleted.append(name)
    return deleted
