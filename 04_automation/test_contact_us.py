import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement, submit_contact_form

def test_contact_form_happy_path(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/contact-us/")
    # We do a mock submit or verify components are ready
    name_input = findElement(page, "contact_us.textbox.name")
    expect(name_input).to_be_visible()
    email_input = findElement(page, "contact_us.textbox.email")
    expect(email_input).to_be_visible()
    msg_input = findElement(page, "contact_us.textbox.message")
    expect(msg_input).to_be_visible()
    
    # Fill values
    name_input.fill("John Doe")
    email_input.fill("johndoe@example.com")
    msg_input.fill("Requesting QA Automated suite details.")
    
    send_btn = findElement(page, "contact_us.button.send")
    expect(send_btn).to_be_visible()

def test_office_tabs(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/contact-us/")
    tab = findElement(page, "contact_us.tab.us_headquarter")
    expect(tab).to_be_visible()
    tab.click()
    
    india_tab = findElement(page, "contact_us.tab.india_office")
    expect(india_tab).to_be_visible()
    india_tab.click()

def test_external_links(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/contact-us/")
    mail_lnk = findElement(page, "contact_us.link.infortctekcom")
    expect(mail_lnk).to_be_visible()
