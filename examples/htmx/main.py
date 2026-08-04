import asyncio
from datetime import datetime
from html import escape

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

# In-memory state (resets when the process restarts).
users = [{"id": 1, "name": "Alice"}, {"id": 2, "name": "Bob"}]
search_items = ["Python", "Starlette", "Jinja2", "htmx", "HTML", "HTTP"]
POLL_LIMIT = 3
preserve_counter = 0


async def homepage(request: Request):
    return templates.TemplateResponse(request, "home.html")


# --- Mental model ---


async def blog(request: Request):
    return templates.TemplateResponse(request, "mental_model/blog.html")


async def register(request: Request):
    if request.method == "POST":
        form = await request.form()
        email = form.get("email", "")
        return templates.TemplateResponse(
            request,
            "mental_model/register_result.html",
            {"email": email},
        )
    return templates.TemplateResponse(request, "mental_model/register.html")


async def clicked(request: Request):
    return HTMLResponse('<output id="output">Clicked!</output>')


async def demo_mental_model(request: Request):
    return templates.TemplateResponse(request, "mental_model/demo.html")


# --- Controls ---


async def messages(request: Request):
    return HTMLResponse("<div>You have 3 new messages</div>")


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


async def contact(request: Request):
    form = await request.form()
    email = form.get("email", "")
    return HTMLResponse(f"<p>Thank you! We received {escape(email)}.</p>")


async def search(request: Request):
    q = request.query_params.get("q", "").strip().lower()
    if not q:
        return HTMLResponse("<p>Type to search…</p>")
    matches = [item for item in search_items if q in item.lower()]
    if not matches:
        return HTMLResponse(f"<p>No results for «{escape(q)}»</p>")
    items = "".join(f"<li>{escape(m)}</li>" for m in matches)
    return HTMLResponse(f"<ul>{items}</ul>")


async def news(request: Request):
    now = datetime.now().strftime("%H:%M:%S")
    return HTMLResponse(f"<p>News at {now}</p>")


async def messages_poll(request: Request):
    n = int(request.query_params.get("n", "0"))
    if n >= POLL_LIMIT:
        return HTMLResponse("<div class='poll-done'>Done loading messages!</div>")
    next_n = n + 1
    return HTMLResponse(
        f'<div hx-get="/messages-poll?n={next_n}" '
        f'hx-trigger="load delay:1s" hx-swap="outerHTML">'
        f"Loading… {next_n}/{POLL_LIMIT}</div>"
    )


async def click(request: Request):
    await asyncio.sleep(1)
    return HTMLResponse("<span>Loaded!</span>")


async def swap(request: Request):
    return HTMLResponse(
        '<div id="video-elt">'
        '<iframe id="video" width="791" height="445" '
        'src="https://www.youtube.com/embed/dQw4w9WgXcQ"></iframe>'
        "<h1>Title</h1>"
        "</div>"
    )


async def demo_controls(request: Request):
    return templates.TemplateResponse(request, "controls/messages.html")


async def demo_search(request: Request):
    return templates.TemplateResponse(request, "controls/search.html")


async def demo_polling(request: Request):
    return templates.TemplateResponse(request, "controls/polling.html")


async def demo_indicators(request: Request):
    return templates.TemplateResponse(request, "controls/indicators.html")


async def demo_morph(request: Request):
    return templates.TemplateResponse(request, "controls/morph.html")


async def demo_methods(request: Request):
    return templates.TemplateResponse(request, "controls/methods.html")


# --- Requests & responses ---


async def data(request: Request):
    if request.query_params.get("found", "1") == "0":
        return HTMLResponse("<p>Not found</p>", status_code=404)
    return HTMLResponse("<p>Data loaded successfully!</p>")


async def submit(request: Request):
    form = await request.form()
    force = form.get("force_status", "").strip()
    email = form.get("email", "")
    if force == "422":
        return HTMLResponse(
            "<p class='error'>Email is invalid.</p>", status_code=422
        )
    if force == "500":
        return HTMLResponse("<p class='error'>Server error.</p>", status_code=500)
    if force == "503":
        return HTMLResponse(
            "<p class='error'>Service unavailable.</p>", status_code=503
        )
    return HTMLResponse(f"<p>Submitted: {escape(email)}</p>")


async def demo_status(request: Request):
    return templates.TemplateResponse(request, "requests/status.html")


# --- Scripting ---


async def example(request: Request):
    form = await request.form()
    text = form.get("text", "")
    return HTMLResponse(f"<p>Echo: {escape(text)}</p>")


async def items(request: Request):
    form = await request.form()
    order = form.get("order", "")
    return HTMLResponse(f"<p>Order saved: {order}</p>")


async def demo_sortable(request: Request):
    return templates.TemplateResponse(request, "scripting/sortable.html")


async def demo_hx_on(request: Request):
    return templates.TemplateResponse(request, "scripting/hx_on.html")


# --- Multi-target updates ---


async def submit_oob(request: Request):
    form = await request.form()
    name = escape(form.get("name", ""))
    return HTMLResponse(
        f'<div id="message" hx-swap-oob="true">Form submitted successfully!</div>'
        f'<form id="my-form" hx-post="/submit-oob" hx-target="#my-form" hx-swap="outerHTML">'
        f'<label>Name: <input name="name" value="{name}"></label> '
        f'<button type="submit">Submit</button>'
        f"</form>"
    )


async def submit_partials(request: Request):
    form = await request.form()
    msg = escape(form.get("message", "New message"))
    return HTMLResponse(
        f'<hx-partial hx-target="#messages" hx-swap="beforeend">'
        f'<div class="message">{msg}</div>'
        f"</hx-partial>"
        f'<hx-partial hx-target="#notifications">'
        f'<span class="badge">5</span>'
        f"</hx-partial>"
        f'<form id="my-form" hx-post="/submit-partials" hx-target="#my-form" hx-swap="outerHTML">'
        f'<label>Message: <input name="message" value=""></label> '
        f'<button type="submit">Submit</button>'
        f"</form>"
    )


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


async def preserve_update(request: Request):
    global preserve_counter
    preserve_counter += 1
    return HTMLResponse(
        f'<p>Counter: <span id="counter-display" class="counter-display">'
        f"{preserve_counter}</span></p>"
        '<video id="my-video" hx-preserve="true" width="320" height="180" controls>'
        '<source src="https://interactive-examples.mdn.mozilla.net/media/cc0-videos/flower.webm" '
        'type="video/webm">'
        "</video>"
    )


async def demo_oob(request: Request):
    return templates.TemplateResponse(request, "multi_target/oob.html")


async def demo_partials(request: Request):
    return templates.TemplateResponse(request, "multi_target/partials.html")


async def demo_select_oob(request: Request):
    return templates.TemplateResponse(request, "multi_target/select_oob.html")


async def demo_preserve(request: Request):
    return templates.TemplateResponse(request, "multi_target/preserve.html")


routes = [
    Route("/", homepage),
    # Mental model
    Route("/blog", blog),
    Route("/register", register, methods=["GET", "POST"]),
    Route("/clicked", clicked, methods=["POST"]),
    Route("/demos/mental-model", demo_mental_model),
    # Controls
    Route("/messages", messages),
    Route("/users", users_handler, methods=["GET", "POST"]),
    Route("/users/1", user_detail, methods=["PUT", "PATCH", "DELETE"]),
    Route("/contact", contact, methods=["POST"]),
    Route("/search", search),
    Route("/news", news),
    Route("/messages-poll", messages_poll),
    Route("/click", click),
    Route("/swap", swap),
    Route("/demos/controls", demo_controls),
    Route("/demos/search", demo_search),
    Route("/demos/polling", demo_polling),
    Route("/demos/indicators", demo_indicators),
    Route("/demos/morph", demo_morph),
    Route("/demos/methods", demo_methods),
    # Requests & responses
    Route("/data", data),
    Route("/submit", submit, methods=["POST"]),
    Route("/demos/status", demo_status),
    # Scripting
    Route("/example", example, methods=["POST"]),
    Route("/items", items, methods=["POST"]),
    Route("/demos/sortable", demo_sortable),
    Route("/demos/hx-on", demo_hx_on),
    # Multi-target
    Route("/submit-oob", submit_oob, methods=["POST"]),
    Route("/submit-partials", submit_partials, methods=["POST"]),
    Route("/submit-select-oob", submit_select_oob, methods=["POST"]),
    Route("/demos/oob", demo_oob),
    Route("/demos/partials", demo_partials),
    Route("/demos/select-oob", demo_select_oob),
    Route("/demos/preserve", demo_preserve),
    Route("/preserve-update", preserve_update),
    Mount("/site", app=StaticFiles(directory="site"), name="site"),
]

app = Starlette(debug=True, routes=routes)
