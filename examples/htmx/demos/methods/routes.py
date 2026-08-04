from html import escape

from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    users = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]

    async def users_handler(request: Request):
        if request.method == "POST":
            users.append({"id": len(users) + 1, "name": f"User {len(users) + 1}"})
            return HTMLResponse(f"<p>Created user #{len(users)}</p>")
        items = "".join(f"<li>{escape(u['name'])}</li>" for u in users)
        return HTMLResponse(f"<ul>{items}</ul>")

    async def user_detail(request: Request):
        if request.method == "PUT":
            return HTMLResponse("<p>User 1 updated (PUT)</p>")
        if request.method == "PATCH":
            return HTMLResponse("<p>User 1 patched (PATCH)</p>")
        if request.method == "DELETE":
            return HTMLResponse("<p>User 1 deleted</p>")
        return HTMLResponse("<p>Method not allowed</p>", status_code=405)

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/methods/page.html")

    return [
        Route("/users", users_handler, methods=["GET", "POST"]),
        Route("/users/1", user_detail, methods=["PUT", "PATCH", "DELETE"]),
        Route("/demos/methods", page),
    ]
