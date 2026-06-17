import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_cloud_solutions_carousel(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/services/cloud-solutions/")
    next_btn = findElement(page, "cloud_solutions.button.next")
    expect(next_btn).to_be_visible()
    next_btn.click()
    page.wait_for_timeout(1000)
    prev_btn = findElement(page, "cloud_solutions.button.previous")
    expect(prev_btn).to_be_visible()

def test_cloud_solutions_expert(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/services/cloud-solutions/")
    cta = findElement(page, "cloud_solutions.link.speak_to_our_expert")
    expect(cta).to_be_visible()
