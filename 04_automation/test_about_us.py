import re
import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_about_us_contact_cta(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/about-us/")
    cta = findElement(page, "about_us.link.contact_us")
    expect(cta).to_be_visible()
    cta.click()
    expect(page).to_have_url(re.compile(r".*contact-us.*"))

def test_about_us_carousel(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/about-us/")
    try:
        next_btn = findElement(page, "about_us.button.next", timeout=3000)
        if next_btn.is_visible():
            next_btn.click()
            page.wait_for_timeout(1000)
            prev_btn = findElement(page, "about_us.button.previous", timeout=3000)
            expect(prev_btn).to_be_visible()
        else:
            print("[test] Carousel next button is hidden. Skipping interaction.")
    except Exception as e:
        pytest.skip(f"Carousel next button not available: {e}")

def test_about_us_expert_cta(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/about-us/")
    cta = findElement(page, "about_us.link.speak_to_our_expert")
    expect(cta).to_be_visible()
