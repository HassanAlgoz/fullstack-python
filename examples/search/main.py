import math

from starlette.applications import Starlette
from starlette.requests import Request
from starlette.routing import Route
from starlette.templating import Jinja2Templates

templates = Jinja2Templates(directory="templates")

zen_of_python = [
    "Beautiful is better than ugly.",
    "Explicit is better than implicit.",
    "Simple is better than complex.",
    "Complex is better than complicated.",
    "Flat is better than nested.",
    "Sparse is better than dense.",
    "Readability counts.",
    "Special cases aren't special enough to break the rules.",
    "Although practicality beats purity.",
    "Errors should never pass silently.",
    "Unless explicitly silenced.",
    "In the face of ambiguity, refuse the temptation to guess.",
    "There should be one-- and preferably only one --obvious way to do it.",
    "Although that way may not be obvious at first unless you're Dutch.",
    "Now is better than never.",
    "Although never is often better than *right* now.",
    "If the implementation is hard to explain, it's a bad idea.",
    "If the implementation is easy to explain, it may be a good idea.",
    "Namespaces are one honking great idea -- let's do more of those!",
]


def search_algorithm(query: str, documents: list[str]) -> list[str]:
    return [
        doc
        for doc in documents
        if query.lower() in doc.lower()
    ]


def paginate(total: int, page: int, per_page: int):
    total_pages = math.ceil(total / per_page)
    has_next = page < total_pages
    has_previous = page > 1
    next_page = page + 1 if has_next else None
    previous_page = page - 1 if has_previous else None

    return {
        "page": page,
        "per_page": per_page,
        "total_count": total,
        "total_pages": total_pages,
        "has_next": has_next,
        "has_previous": has_previous,
        "next_page": next_page,
        "previous_page": previous_page,
    }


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
