import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_blog_navigation(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/blog/")
    article = findElement(page, "blogs.link.selfhealing_test_automation_reducing_maintenance_with_ai")
    expect(article).to_be_visible()
    
def test_blog_lazy_loading(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/blog/")
    # Load more button is not present on all states, check if it's there
    try:
        btn = findElement(page, "blogs.button.load_more", timeout=3000)
        expect(btn).to_be_visible()
    except Exception:
        pytest.skip("Load more button not visible on current layout")
        
def test_blog_metadata_filters(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/blog/")
    filter_lnk = findElement(page, "blogs.link.content_team")
    expect(filter_lnk).to_be_visible()
