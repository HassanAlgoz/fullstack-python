from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def swap(request: Request):
        return HTMLResponse(
            '<div id="video-elt">'
            '<iframe id="video" width="791" height="445" '
            'src="https://www.youtube.com/embed/dQw4w9WgXcQ"></iframe>'
            "<h1>Title</h1>"
            "</div>"
        )

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/morph/page.html")

    return [
        Route("/swap", swap),
        Route("/demos/morph", page),
    ]
