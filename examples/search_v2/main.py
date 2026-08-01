from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Route
from starlette.templating import Jinja2Templates

from utils import paginate, search_algorithm
from data import zen_of_python

templates = Jinja2Templates(directory="templates")

def search_page(request: Request):
    query = request.query_params.get("q", "")
    results = search_algorithm(query, zen_of_python)
    return templates.TemplateResponse(
        request,
        "search-page.html",
        context={
            "query": query,
            "results": results,
            "results_count": len(results),
        },
    )


def search_page_paginated(request: Request):
    query = request.query_params.get("q", "")
    page = int(request.query_params.get("page", 1))
    per_page = int(request.query_params.get("per_page", 5))

    results = search_algorithm(query, zen_of_python) if query else zen_of_python
    results_count = len(results)
    idx_start = (page - 1) * per_page
    idx_end = idx_start + per_page
    results_sliced = results[idx_start:idx_end]

    paging = paginate(results_count, page, per_page)
    return templates.TemplateResponse(
        request,
        "search-page-paginated.html",
        context={
            "query": query,
            "results": results_sliced,
            "results_count": results_count,
            **paging,
        },
    )


routes = [
    Route("/search", search_page),
    Route("/search/paginated", search_page_paginated),
]
app = Starlette(debug=True, routes=routes)
