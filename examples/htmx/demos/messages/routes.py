from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def messages(request: Request):
        return HTMLResponse("<div>You have 3 new messages</div>")

    async def contact(request: Request):
        form = await request.form()
        email = form.get("email", "")
        return HTMLResponse(f"<p>Thank you! We received {escape(email)}.</p>")

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/messages/page.html")

    return [
        Route("/messages", messages),
        Route("/contact", contact, methods=["POST"]),
        Route("/demos/messages", page),
        Route("/demos/controls", page),
    ]
