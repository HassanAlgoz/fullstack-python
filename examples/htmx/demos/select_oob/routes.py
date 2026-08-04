from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Route


def get_routes(templates):
    async def submit_select_oob(request: Request):
        return HTMLResponse(
            '<div id="message">Updated message area</div>'
            '<div id="counter"><span class="badge">42</span></div>'
            '<form id="my-form" hx-post="/submit-select-oob" hx-target="#my-form" '
            'hx-select-oob="#message, #counter">'
            '<label>Name: <input name="name" value=""></label> '
            '<button type="submit">Submit</button>'
            "</form>"
        )

    async def page(request: Request):
        return templates.TemplateResponse(request, "demos/select_oob/page.html")

    return [
        Route("/submit-select-oob", submit_select_oob, methods=["POST"]),
        Route("/demos/select-oob", page),
    ]
