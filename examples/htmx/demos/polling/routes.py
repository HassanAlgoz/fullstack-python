from datetime import datetime

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    poll_limit = 3

    async def news(request: Request):
        now = datetime.now().strftime("%H:%M:%S")
        return HTMLResponse(f"<p>News at {now}</p>")

    async def messages_poll(request: Request):
        n = int(request.query_params.get("n", "0"))
        if n >= poll_limit:
            return HTMLResponse("<div class='poll-done'>Done loading messages!</div>")
        next_n = n + 1
        return HTMLResponse(
            f'<div hx-get="/messages-poll?n={next_n}" '
            f'hx-trigger="load delay:1s" hx-swap="outerHTML">'
            f"Loading… {next_n}/{poll_limit}</div>"
        )

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/polling/page.html")

    return [
        Route("/news", news),
        Route("/messages-poll", messages_poll),
        Route("/demos/polling", page),
    ]
