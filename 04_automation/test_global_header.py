import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement, hover_element

def test_header_navigation(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    about = findElement(page, "global_header.link.about_us")
    expect(about).to_be_visible()
    services = findElement(page, "global_header.link.services")
    expect(services).to_be_visible()

def test_header_dropdown(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/")
    services = findElement(page, "global_header.link.services")
    expect(services).to_be_visible()
    services.hover()
    
    devops = findElement(page, "global_header.link.devops_solutions")
    expect(devops).to_be_visible()
