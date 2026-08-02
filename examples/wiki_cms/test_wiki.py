from wiki import (
    expand_wikilinks,
    heading_id,
    reading_time_minutes,
    render_markdown,
    slugify,
)


def test_slugify_arabic():
    assert slugify("العميل") == "العميل"
    assert slugify("  HTTP  ") == "HTTP"


def test_heading_id():
    assert heading_id("ما هو DNS") == "ما-هو-DNS"


def test_reading_time_minimum():
    assert reading_time_minutes("كلمة") == 1


def test_reading_time_long():
    text = " ".join(["كلمة"] * 450)
    assert reading_time_minutes(text) == 2


def test_wikilink_simple():
    out = expand_wikilinks("انظر [[الخادم]]", known={"الخادم"})
    assert "[الخادم](/posts/الخادم)" in out


def test_wikilink_full_obsidian():
    out = expand_wikilinks(
        "[[DNS#ما هو DNS|نظام أسماء النطاقات]]",
        known={"DNS"},
    )
    assert "[نظام أسماء النطاقات](/posts/DNS#ما-هو-DNS)" in out


def test_wikilink_broken():
    out = expand_wikilinks("[[غير موجود]]", known=set())
    assert 'class="wikilink broken"' in out


def test_render_includes_heading_id():
    html = render_markdown("# عنوان\n\nنص")
    assert 'id="عنوان"' in html
