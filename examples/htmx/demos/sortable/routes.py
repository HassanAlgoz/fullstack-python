from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def items(request: Request):
        form = await request.form()
        order = form.get("order", "")
        return HTMLResponse(f"<p>Order saved: {order}</p>")

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/sortable/page.html")

    return [
        Route("/items", items, methods=["POST"]),
        Route("/demos/sortable", page),
    ]
