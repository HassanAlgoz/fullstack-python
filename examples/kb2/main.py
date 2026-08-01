from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates

from data import SCHOLARS

templates = Jinja2Templates(directory="templates")


def format_year(year: int | None) -> str:
    if year is None:
        return "؟"
    return f"{year} هـ"


def could_have_met(a: dict, b: dict) -> bool | None:
    if (
        a["birth"] is None
        or a["death"] is None
        or b["birth"] is None
        or b["death"] is None
    ):
        return None
    return a["birth"] <= b["death"] and b["birth"] <= a["death"]


def meet_page(request: Request):
    q1 = request.query_params.get("q1", "").strip()
    q2 = request.query_params.get("q2", "").strip()

    scholar1 = SCHOLARS.get(q1) if q1 else None
    scholar2 = SCHOLARS.get(q2) if q2 else None

    verdict = None
    if q1 and q2:
        if scholar1 is None or scholar2 is None:
            verdict = "غير معلوم"
        else:
            result = could_have_met(scholar1, scholar2)
            if result is None:
                verdict = "غير معلوم"
            elif result:
                verdict = "نعم، كان من الممكن أن يلتقيا"
            else:
                verdict = "لا، لم يكن من الممكن أن يلتقيا"

    return templates.TemplateResponse(
        request,
        "meet-page.html",
        context={
            "q1": q1,
            "q2": q2,
            "names": list(SCHOLARS.keys()),
            "scholar1": scholar1,
            "scholar2": scholar2,
            "verdict": verdict,
            "birth1": format_year(scholar1["birth"]) if scholar1 else None,
            "death1": format_year(scholar1["death"]) if scholar1 else None,
            "birth2": format_year(scholar2["birth"]) if scholar2 else None,
            "death2": format_year(scholar2["death"]) if scholar2 else None,
        },
    )


def search_page(request: Request):
    q = request.query_params.get("q", "").strip()
    scholar = SCHOLARS.get(q) if q else None

    return templates.TemplateResponse(
        request,
        "search-page.html",
        context={
            "q": q,
            "scholar": scholar,
            "birth": format_year(scholar["birth"]) if scholar else None,
            "death": format_year(scholar["death"]) if scholar else None,
        },
    )


routes = [
    Route("/", meet_page),
    Route("/search", search_page),
    Mount("/site", app=StaticFiles(directory="site"), name="site"),
]

app = Starlette(debug=True, routes=routes)
