from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def example(request: Request):
        form = await request.form()
        text = form.get("text", "")
        return HTMLResponse(f"<p>Echo: {escape(text)}</p>")

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/hx_on/page.html")

    return [
        Route("/example", example, methods=["POST"]),
        Route("/demos/hx-on", page),
    ]
