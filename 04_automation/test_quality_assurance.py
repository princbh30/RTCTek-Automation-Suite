import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_qa_redirections(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/services/quality-assurance/")
    brand_btn = findElement(page, "quality_assurance.button.brand_assurance")
    expect(brand_btn).to_be_visible()
    
    expert_lnk = findElement(page, "quality_assurance.link.speak_to_our_expert")
    expect(expert_lnk).to_be_visible()

def test_qa_carousel(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/services/quality-assurance/")
    next_btn = findElement(page, "quality_assurance.button.next")
    expect(next_btn).to_be_visible()
    next_btn.click()
    page.wait_for_timeout(1000)
    prev_btn = findElement(page, "quality_assurance.button.previous")
    expect(prev_btn).to_be_visible()
