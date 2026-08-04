from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    search_items = ["Python", "Starlette", "Jinja2", "htmx", "HTML", "HTTP"]

    async def search(request: Request):
        q = request.query_params.get("q", "").strip().lower()
        if not q:
            return HTMLResponse("<p>Type to search…</p>")
        matches = [item for item in search_items if q in item.lower()]
        if not matches:
            return HTMLResponse(f"<p>No results for «{escape(q)}»</p>")
        items = "".join(f"<li>{escape(match)}</li>" for match in matches)
        return HTMLResponse(f"<ul>{items}</ul>")

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/search/page.html")

    return [
        Route("/search", search),
        Route("/demos/search", page),
    ]
