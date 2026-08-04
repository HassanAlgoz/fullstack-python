from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def submit_oob(request: Request):
        form = await request.form()
        name = escape(form.get("name", ""))
        return HTMLResponse(
            f'<div id="message" hx-swap-oob="true">Form submitted successfully!</div>'
            f'<form id="my-form" hx-post="/submit-oob" hx-target="#my-form" hx-swap="outerHTML">'
            f'<label>Name: <input name="name" value="{name}"></label> '
            f'<button type="submit">Submit</button>'
            f"</form>"
        )

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/oob/page.html")

    return [
        Route("/submit-oob", submit_oob, methods=["POST"]),
        Route("/demos/oob", page),
    ]
