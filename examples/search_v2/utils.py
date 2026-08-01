import math


def search_algorithm(query: str, documents: list[str]) -> list[str]:
    return [
        doc
        for doc in documents
        if query.lower() in doc.lower()
    ]


def paginate(total: int, page: int, per_page: int):
    """
    Returns a dictionary of pagination info.

    Args:
        total (int): Total number of items.
        page (int): Current page (1-based).
        per_page (int): Items per page.

    Returns:
        dict: {page, per_page, total_count, total_pages, has_next, has_previous, next_page, previous_page}

    Examples:
        >>> paginate(23, 1, 5)
        {'page': 1, 'per_page': 5, 'total_count': 23, 'total_pages': 5, 'has_next': True, 'has_previous': False, 'next_page': 2, 'previous_page': None}

        >>> paginate(4, 1, 10)
        {'page': 1, 'per_page': 10, 'total_count': 4, 'total_pages': 1, 'has_next': False, 'has_previous': False, 'next_page': None, 'previous_page': None}

        >>> paginate(0, 1, 10)
        {'page': 1, 'per_page': 10, 'total_count': 0, 'total_pages': 0, 'has_next': False, 'has_previous': False, 'next_page': None, 'previous_page': None}
    """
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


if __name__ == "__main__":
    import doctest
    doctest.testmod()
