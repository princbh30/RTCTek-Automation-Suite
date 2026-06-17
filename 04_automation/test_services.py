import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_services_find_out_more(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/services/")
    link1 = findElement(page, "services.link.find_out_more")
    expect(link1).to_be_visible()
    link2 = findElement(page, "services.link.find_out_more_2")
    expect(link2).to_be_visible()

def test_services_carousel(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/services/")
    next_btn = findElement(page, "services.button.next")
    expect(next_btn).to_be_visible()
    next_btn.click()
    page.wait_for_timeout(1000)
    prev_btn = findElement(page, "services.button.previous")
    expect(prev_btn).to_be_visible()
