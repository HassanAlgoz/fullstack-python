"""Flight Booker demo: HTML page + JSON API for Fetch from the browser."""

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import JSONResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from utils import can_book, confirmation_message, default_options

templates = Jinja2Templates(directory="templates")


async def homepage(request: Request):
    return templates.TemplateResponse(request, "index.html")


async def api_options(_request: Request):
    return JSONResponse(default_options())


async def api_book(request: Request):
    body = await request.json()
    flight_type = str(body.get("type", "")).strip()
    start = str(body.get("start", "")).strip()
    return_at = str(body.get("return", "")).strip()

    if not can_book(flight_type, start, return_at):
        return JSONResponse({"error": "لا يمكن الحجز: تحقق من المواعيد ونوع الرحلة"}, status_code=400)

    return JSONResponse(
        {"message": confirmation_message(flight_type, start, return_at)}
    )


routes = [
    Route("/", homepage),
    Route("/api/options", api_options, methods=["GET"]),
    Route("/api/book", api_book, methods=["POST"]),
    Mount("/site", app=StaticFiles(directory="site"), name="site"),
]

app = Starlette(debug=True, routes=routes)
