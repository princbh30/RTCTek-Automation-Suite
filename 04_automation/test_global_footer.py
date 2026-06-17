import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_footer_links(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    qa_lnk = findElement(page, "global_footer.link.quality_assurance")
    expect(qa_lnk).to_be_visible()
    
    privacy = findElement(page, "global_footer.link.privacy_policy")
    expect(privacy).to_be_visible()

def test_footer_tabs(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    tab = findElement(page, "global_footer.tab.usa_headquarter")
    expect(tab).to_be_visible()
