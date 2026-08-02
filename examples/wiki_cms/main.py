from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import RedirectResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

import wiki

templates = Jinja2Templates(directory="templates")
wiki.ensure_dirs()


async def homepage(request: Request):
    return templates.TemplateResponse(
        request,
        "index.html",
        context={"posts": wiki.list_posts()},
    )


async def view_post(request: Request):
    slug = request.path_params["slug"]
    body = wiki.read_post(slug)
    if body is None:
        return templates.TemplateResponse(
            request,
            "missing.html",
            context={"slug": slug},
            status_code=404,
        )
    return templates.TemplateResponse(
        request,
        "view.html",
        context={
            "slug": slug,
            "title": slug,
            "html_body": wiki.render_markdown(body),
            "reading_minutes": wiki.reading_time_minutes(body),
            "versions": wiki.list_versions(slug),
        },
    )


async def new_post(request: Request):
    error = None
    title = ""
    body = ""
    if request.method == "POST":
        form = await request.form()
        title = (form.get("title") or "").strip()
        body = form.get("body") or ""
        if not title:
            error = "العنوان مطلوب"
        else:
            slug = wiki.slugify(title)
            if wiki.read_post(slug) is not None:
                error = "مقال بهذا الاسم موجود مسبقاً"
            else:
                # Store with first heading matching title for clarity
                content = body if body.strip().startswith("#") else f"# {title}\n\n{body}"
                wiki.write_post(slug, content, save_version=False)
                # Rename file to use title stem consistently: slugify(title)
                return RedirectResponse(f"/posts/{slug}", status_code=303)
    return templates.TemplateResponse(
        request,
        "edit.html",
        context={
            "mode": "new",
            "slug": "",
            "title": title,
            "body": body,
            "error": error,
        },
    )


async def edit_post(request: Request):
    slug = request.path_params["slug"]
    existing = wiki.read_post(slug)
    if existing is None:
        return RedirectResponse("/", status_code=303)

    error = None
    body = existing
    if request.method == "POST":
        form = await request.form()
        body = form.get("body") or ""
        wiki.write_post(slug, body, save_version=True)
        return RedirectResponse(f"/posts/{slug}", status_code=303)

    return templates.TemplateResponse(
        request,
        "edit.html",
        context={
            "mode": "edit",
            "slug": slug,
            "title": slug,
            "body": body,
            "error": error,
        },
    )


async def delete_post(request: Request):
    slug = request.path_params["slug"]
    if request.method == "POST":
        wiki.delete_post(slug)
    return RedirectResponse("/", status_code=303)


async def versions_list(request: Request):
    slug = request.path_params["slug"]
    if wiki.read_post(slug) is None and not wiki.list_versions(slug):
        return RedirectResponse("/", status_code=303)
    return templates.TemplateResponse(
        request,
        "versions.html",
        context={
            "slug": slug,
            "versions": wiki.list_versions(slug),
        },
    )


async def view_version(request: Request):
    slug = request.path_params["slug"]
    stamp = request.path_params["stamp"]
    body = wiki.read_version(slug, stamp)
    if body is None:
        return RedirectResponse(f"/posts/{slug}/versions", status_code=303)
    return templates.TemplateResponse(
        request,
        "version_view.html",
        context={
            "slug": slug,
            "stamp": stamp,
            "html_body": wiki.render_markdown(body),
            "raw_body": body,
            "reading_minutes": wiki.reading_time_minutes(body),
        },
    )


async def restore_version(request: Request):
    slug = request.path_params["slug"]
    stamp = request.path_params["stamp"]
    if request.method == "POST":
        wiki.restore_version(slug, stamp)
    return RedirectResponse(f"/posts/{slug}", status_code=303)


routes = [
    Route("/", homepage),
    Route("/posts/new", new_post, methods=["GET", "POST"]),
    Route("/posts/{slug}", view_post),
    Route("/posts/{slug}/edit", edit_post, methods=["GET", "POST"]),
    Route("/posts/{slug}/delete", delete_post, methods=["POST"]),
    Route("/posts/{slug}/versions", versions_list),
    Route("/posts/{slug}/versions/{stamp}", view_version),
    Route(
        "/posts/{slug}/versions/{stamp}/restore",
        restore_version,
        methods=["POST"],
    ),
    Mount("/site", app=StaticFiles(directory="site"), name="site"),
]

app = Starlette(debug=True, routes=routes)
