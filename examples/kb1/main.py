from html import escape

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.responses import HTMLResponse
from starlette.routing import Mount, Route
from starlette.staticfiles import StaticFiles

from data import SCHOLARS


def _format_year(year: int | None) -> str:
    if year is None:
        return "؟"
    return f"{year} هـ"


def _search_form(query: str = "") -> str:
    # escape: replaces special characters "&", "<" and ">" to HTML-safe sequences.
    # If the optional flag quote is true (the default), the quotation mark characters,
    # both double quote (") and single quote (') characters are also translated.
    value = escape(query)
    return f"""
    <form action="/search" method="GET">
      <input
        type="search"
        name="q"
        value="{value}"
        placeholder="ابحث عن عالم…"
        autocomplete="off"
        autofocus
      />
      <button type="submit">بحث</button>
    </form>
    """


def _page(title: str, body: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="/site/styles.css" />
</head>
<body>
  {body}
</body>
</html>
"""


def homepage(request: Request) -> HTMLResponse:
    body = f"""
    <h1>قاعدة المعرفة</h1>
    {_search_form()}
    """
    return HTMLResponse(_page("قاعدة المعرفة", body))


def search(request: Request) -> HTMLResponse:
    query = request.query_params.get("q", "").strip()
    scholar = SCHOLARS.get(query)

    if scholar is None:
        result = f"""
        <p>لم يُعثر على نتيجة لـ «{escape(query)}».</p>
        """
    else:
        result = f"""
        <section>
          <h2>{escape(scholar["full_name"])}</h2>
          <dl>
            <dt>تاريخ الميلاد</dt>
            <dd>{_format_year(scholar["birth"])}</dd>
            <dt>تاريخ الوفاة</dt>
            <dd>{_format_year(scholar["death"])}</dd>
          </dl>
        </section>
        """

    body = f"""
    {_search_form(query)}
    {result}
    <p><a href="/">العودة للرئيسية</a></p>
    """
    return HTMLResponse(_page("نتائج البحث", body))


routes = [
    Route("/", homepage),
    Route("/search", search),
    Mount("/site", app=StaticFiles(directory="site"), name="site"),
]

app = Starlette(debug=True, routes=routes)
