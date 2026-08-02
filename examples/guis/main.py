from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from utils import RATES_TO_USD, c_to_f, convert_currency, f_to_c

templates = Jinja2Templates(directory="templates")

# In-memory counter for the teaching demo (resets when the process restarts).
counter_value = 0


async def homepage(request: Request):
    return templates.TemplateResponse(request, "home.html")


async def counter(request: Request):
    global counter_value
    if request.method == "POST":
        form = await request.form()
        if "increment" in form:
            counter_value += 1
        elif "reset" in form:
            counter_value = 0
    return templates.TemplateResponse(
        request,
        "counter.html",
        context={"count": counter_value},
    )


async def temp(request: Request):
    celsius = ""
    fahrenheit = ""
    error = None

    if request.method == "POST":
        form = await request.form()
        which = form.get("which", "c")
        try:
            if which == "c":
                raw = form.get("celsius", "").strip()
                if raw == "":
                    raise ValueError("أدخل قيمة بالدرجة المئوية")
                c_val = float(raw)
                celsius = raw
                fahrenheit = f"{c_to_f(c_val):.2f}"
            else:
                raw = form.get("fahrenheit", "").strip()
                if raw == "":
                    raise ValueError("أدخل قيمة بالفهرنهايت")
                f_val = float(raw)
                fahrenheit = raw
                celsius = f"{f_to_c(f_val):.2f}"
        except ValueError as exc:
            error = str(exc)
            celsius = form.get("celsius", "")
            fahrenheit = form.get("fahrenheit", "")

    return templates.TemplateResponse(
        request,
        "temp.html",
        context={
            "celsius": celsius,
            "fahrenheit": fahrenheit,
            "error": error,
        },
    )


async def currency(request: Request):
    amount = "1"
    from_code = "USD"
    to_code = "SAR"
    result = None
    error = None
    codes = sorted(RATES_TO_USD.keys())

    if request.method == "POST":
        form = await request.form()
        amount = form.get("amount", "1").strip()
        from_code = form.get("from_code", "USD").upper()
        to_code = form.get("to_code", "SAR").upper()
        try:
            value = float(amount)
            result = round(convert_currency(value, from_code, to_code), 4)
        except ValueError as exc:
            error = str(exc)

    return templates.TemplateResponse(
        request,
        "currency.html",
        context={
            "amount": amount,
            "from_code": from_code,
            "to_code": to_code,
            "result": result,
            "error": error,
            "codes": codes,
        },
    )


routes = [
    Route("/", homepage),
    Route("/counter", counter, methods=["GET", "POST"]),
    Route("/temp", temp, methods=["GET", "POST"]),
    Route("/currency", currency, methods=["GET", "POST"]),
    Mount("/site", app=StaticFiles(directory="site"), name="site"),
]

app = Starlette(debug=True, routes=routes)
