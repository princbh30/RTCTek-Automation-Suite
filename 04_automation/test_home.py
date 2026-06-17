import re
import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement, click_element, hover_element

def test_hero_cta(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    cta = findElement(page, "home.link.talk_to_our_expert")
    expect(cta).to_be_visible()
    cta.click()
    expect(page).to_have_url(re.compile(r".*(contact-us|consultation|expert).*"))

def test_services_read_more(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    
    # Test read more links sequentially
    for key in ["home.link.read_more", "home.link.read_more_2", "home.link.read_more_3"]:
        link = findElement(page, key)
        expect(link).to_be_visible()

def test_blog_carousel(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    
    next_btn = findElement(page, "home.button.next")
    expect(next_btn).to_be_visible()
    next_btn.click()
    page.wait_for_timeout(1000)
    
    prev_btn = findElement(page, "home.button.previous")
    expect(prev_btn).to_be_visible()
    prev_btn.click()

def test_consultation_cta(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    cta = findElement(page, "home.link.schedule_your_consultation")
    expect(cta).to_be_visible()

def test_social_links(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    lnk = findElement(page, "home.link.linkedin")
    expect(lnk).to_be_visible()
