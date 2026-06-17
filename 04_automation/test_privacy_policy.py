import pytest
from playwright.sync_api import Page, expect
from test_helper import findElement

def test_privacy_policy_redirection(page: Page):
    if not page.url or page.url == "about:blank":
        page.goto("https://rtctek.com/privacy-policy/")
    # Find link pointing back to home
    lnk = findElement(page, "privacy_policy.link.round_the_clock_technologies_innovating_for_digital_success_rtctekcom")
    expect(lnk).to_be_visible()
