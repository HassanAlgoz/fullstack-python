from pathlib import Path
from urllib.parse import urlencode

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import RedirectResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from files import (
    TYPE_ALL,
    FILE_TYPES,
    filter_files,
    list_files,
    safe_delete,
    selected_totals,
    sort_files,
    totals,
)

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


def explorer_context(request: Request) -> dict:
    file_type = request.query_params.get("type", TYPE_ALL)
    order = request.query_params.get("order", "asc")
    if order not in ("asc", "desc"):
        order = "asc"
    if file_type not in (TYPE_ALL, *FILE_TYPES):
        file_type = TYPE_ALL

    all_files = list_files(UPLOAD_DIR)
    all_stats = totals(all_files)
    visible = sort_files(filter_files(all_files, file_type), order)

    selected_names = request.query_params.getlist("selected")
    selected_stats = selected_totals(all_files, selected_names)
    selected_set = set(selected_names)

    for f in visible:
        f["checked"] = f["name"] in selected_set

    return {
        "files": visible,
        "all_stats": all_stats,
        "selected_stats": selected_stats,
        "file_type": file_type,
        "order": order,
        "file_types": FILE_TYPES,
        "selected_names": selected_names,
    }


async def explorer_page(request: Request):
    return templates.TemplateResponse(
        request,
        "explorer.html",
        context=explorer_context(request),
    )


async def upload_page(request: Request):
    if request.method == "POST":
        return await handle_upload(request, "/")
    return templates.TemplateResponse(request, "upload-page.html", context={})


async def upload_page_v2(request: Request):
    if request.method == "POST":
        return await handle_upload(request, "/")
    return templates.TemplateResponse(request, "upload-page-v2.html", context={})


async def delete_files(request: Request):
    async with request.form() as form:
        names = form.getlist("selected")
        file_type = form.get("type", TYPE_ALL)
        order = form.get("order", "asc")
    safe_delete(UPLOAD_DIR, names)
    query = urlencode({"type": file_type, "order": order})
    return RedirectResponse(f"/?{query}", status_code=303)


routes = [
    Route("/", explorer_page),
    Route("/upload", upload_page, methods=["GET", "POST"]),
    Route("/upload/v2", upload_page_v2, methods=["GET", "POST"]),
    Route("/delete", delete_files, methods=["POST"]),
    Mount("/uploads", StaticFiles(directory=str(UPLOAD_DIR)), name="uploads"),
    Mount("/static", StaticFiles(directory=str(BASE_DIR / "static")), name="static"),
]

app = Starlette(debug=True, routes=routes)
