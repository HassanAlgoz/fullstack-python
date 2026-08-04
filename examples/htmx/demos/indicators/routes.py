import asyncio

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def click(request: Request):
        await asyncio.sleep(1)
        return HTMLResponse("<span>Loaded!</span>")

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/indicators/page.html")

    return [
        Route("/click", click),
        Route("/demos/indicators", page),
    ]
