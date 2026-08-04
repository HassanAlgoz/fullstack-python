from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def submit_partials(request: Request):
        form = await request.form()
        msg = escape(form.get("message", "New message"))
        return HTMLResponse(
            f'<hx-partial hx-target="#messages" hx-swap="beforeend">'
            f'<div class="message">{msg}</div>'
            f"</hx-partial>"
            f'<hx-partial hx-target="#notifications">'
            f'<span class="badge">5</span>'
            f"</hx-partial>"
            f'<form id="my-form" hx-post="/submit-partials" hx-target="#my-form" hx-swap="outerHTML">'
            f'<label>Message: <input name="message" value=""></label> '
            f'<button type="submit">Submit</button>'
            f"</form>"
        )

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/partials/page.html")

    return [
        Route("/submit-partials", submit_partials, methods=["POST"]),
        Route("/demos/partials", page),
    ]
