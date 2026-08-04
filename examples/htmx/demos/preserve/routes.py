from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    state = {"counter": 0}

    async def preserve_update(request: Request):
        state["counter"] += 1
        return HTMLResponse(
            f'<p>Counter: <span id="counter-display" class="counter-display">'
            f'{state["counter"]}</span></p>'
            '<video id="my-video" hx-preserve="true" width="320" height="180" controls>'
            '<source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.webm" '
            'type="video/webm">'
            "</video>"
        )

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/preserve/page.html")

    return [
        Route("/preserve-update", preserve_update),
        Route("/demos/preserve", page),
    ]
