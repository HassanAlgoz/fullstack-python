from utils import search_algorithm


def test_search_algorithm():
    docs = [
        "The grass is green",
        "The sky is blue and the grass is green",
        "The ocean is blue",
    ]
    test_cases = [
        ((docs, "green"), [docs[0], docs[1]]),
        ((docs, "blue"), [docs[1], docs[2]]),
        ((docs, "The"), docs),
        ((docs, "the"), docs),
        ((docs, "yellow"), []),
        ((docs, ""), docs),
    ]
    for (docs, query), expected in test_cases:
        got = search_algorithm(query, docs)
        assert got == expected
