from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def data(request: Request):
        if request.query_params.get("found", "1") == "0":
            return HTMLResponse("<p>Not found</p>", status_code=404)
        return HTMLResponse("<p>Data loaded successfully!</p>")

    async def submit(request: Request):
        form = await request.form()
        force = form.get("force_status", "").strip()
        email = form.get("email", "")
        if force == "422":
            return HTMLResponse("<p class='error'>Email is invalid.</p>", status_code=422)
        if force == "500":
            return HTMLResponse("<p class='error'>Server error.</p>", status_code=500)
        if force == "503":
            return HTMLResponse(
                "<p class='error'>Service unavailable.</p>", status_code=503
            )
        return HTMLResponse(f"<p>Submitted: {escape(email)}</p>")

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/status/page.html")

    return [
        Route("/data", data),
        Route("/submit", submit, methods=["POST"]),
        Route("/demos/status", page),
    ]
