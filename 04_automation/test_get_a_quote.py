import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement, submit_quote_form

def test_get_a_quote_happy_path(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/get-a-quote/")
    name = findElement(page, "get_a_quote.textbox.your_name")
    expect(name).to_be_visible()
    org = findElement(page, "get_a_quote.textbox.organization_name")
    expect(org).to_be_visible()
    email = findElement(page, "get_a_quote.textbox.email_address")
    expect(email).to_be_visible()
    
    name.fill("Alice Smith")
    org.fill("ACME Corp")
    email.fill("alice.smith@acme.com")

def test_get_a_quote_external_links(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/get-a-quote/")
    mail_lnk = findElement(page, "get_a_quote.link.infortctekcom")
    expect(mail_lnk).to_be_visible()
