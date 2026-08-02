from pathlib import Path

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import RedirectResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
UPLOAD_DIR = BASE_DIR / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))


async def handle_upload(request: Request, redirect_to: str = "/") -> RedirectResponse:
    async with request.form() as form:
        upload = form["file"]
        filename = Path(upload.filename or "unnamed").name
        data = await upload.read()
        (UPLOAD_DIR / filename).write_bytes(data)
    return RedirectResponse(redirect_to, status_code=303)


def list_uploaded_names() -> list[str]:
    return sorted(
        p.name
        for p in UPLOAD_DIR.iterdir()
        if p.is_file() and not p.name.startswith(".")
    )


async def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        context={"files": list_uploaded_names()},
    )


async def upload_page(request: Request):
    if request.method == "POST":
        return await handle_upload(request, "/")
    return templates.TemplateResponse(request, "upload-page.html", context={})


routes = [
    Route("/", home),
    Route("/upload", upload_page, methods=["GET", "POST"]),
    Mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads"),
]

app = Starlette(debug=True, routes=routes)
