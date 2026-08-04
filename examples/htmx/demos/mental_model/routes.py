from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def blog(request: Request):
        return templates.TemplateResponse(request, "demos/mental_model/blog.html")

    async def register(request: Request):
        if request.method == "POST":
            form = await request.form()
            email = form.get("email", "")
            return templates.TemplateResponse(
                request,
                "demos/mental_model/register_result.html",
                {"email": email},
            )
        return templates.TemplateResponse(request, "demos/mental_model/register.html")

    async def clicked(request: Request):
        return HTMLResponse('<output id="output">Clicked!</output>')

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/mental_model/page.html")

    return [
        Route("/blog", blog),
        Route("/register", register, methods=["GET", "POST"]),
        Route("/clicked", clicked, methods=["POST"]),
        Route("/demos/mental-model", page),
    ]
