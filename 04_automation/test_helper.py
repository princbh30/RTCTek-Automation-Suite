import os
import json
from playwright.sync_api import Locator

LOCATORS_FILE = os.path.join(os.path.dirname(__file__), "..", "03_locators", "locators.json")

class LocatorError(Exception):
    """Custom exception raised when all fallback selectors for an element fail."""
    def __init__(self, element_key, message):
        super().__init__(message)
        self.element_key = element_key

def get_locator_metadata(element_key: str):
    """Retrieve locator metadata from locators.json."""
    if not os.path.exists(LOCATORS_FILE):
        raise FileNotFoundError(f"Locators file not found at {LOCATORS_FILE}")
        
    with open(LOCATORS_FILE, "r") as f:
        locators = json.load(f)
        
    if element_key not in locators:
        raise KeyError(f"Element key '{element_key}' not found in locators.json")
        
    return locators[element_key]

def findElement(page, element_key: str, timeout: int = 10000) -> Locator:
    """
    Finds an element by cycling through its fallback selectors.
    Loops through: primary -> secondary -> tertiary -> quaternary.
    If one fails, it tries the next.
    Raises LocatorError if all fail.
    """
    try:
        metadata = get_locator_metadata(element_key)
    except Exception as e:
        raise LocatorError(element_key, f"Locator metadata lookup failed for '{element_key}': {e}")
        
    selectors = metadata.get("selectors", {})
    fallback_sequence = ["primary", "secondary", "tertiary", "quaternary"]
    
    # Calculate timeout budget per selector
    valid_selectors = [selectors.get(level) for level in fallback_sequence if selectors.get(level)]
    if not valid_selectors:
        raise LocatorError(element_key, f"No valid selectors found for element key: '{element_key}'")
        
    timeout_per_fallback = max(1000, timeout // len(valid_selectors))
    
    last_error = None
    for level in fallback_sequence:
        selector = selectors.get(level)
        if not selector:
            continue
            
        if selector.startswith("/"):
            selector = f"xpath={selector}"
            
        print(f"[findElement] Trying {level} selector for '{element_key}': '{selector}'")
        
        # 1. Try to find a visible matching element first
        try:
            visible_selector = f"{selector} >> visible=true"
            locator = page.locator(visible_selector).first
            locator.wait_for(state="visible", timeout=timeout_per_fallback)
            print(f"[findElement] Success using visible {level} selector for '{element_key}'")
            return locator
        except Exception as e_visible:
            print(f"[findElement] Visible check failed for '{selector}' of '{element_key}': {e_visible}. Trying raw selector...")
            
            # 2. Fall back to raw selector (e.g. if the element is currently hidden but we want to wait for it)
            try:
                locator = page.locator(selector).first
                locator.wait_for(state="visible", timeout=timeout_per_fallback)
                print(f"[findElement] Success using raw {level} selector for '{element_key}'")
                return locator
            except Exception as e_raw:
                print(f"[findElement] Raw {level} selector failed for '{element_key}': {e_raw}")
                last_error = e_raw
            
    # If we reached here, all fallbacks failed
    error_msg = f"Failed to find element key: '{element_key}' using all selectors: {selectors}. Last error: {last_error}"
    print(f"[findElement] ERROR: {error_msg}")
    raise LocatorError(element_key, error_msg)

# Action Helpers

def click_element(page, element_key: str):
    """Find and click an element."""
    locator = findElement(page, element_key)
    locator.click()

def fill_element(page, element_key: str, value: str):
    """Find and fill an input element."""
    locator = findElement(page, element_key)
    locator.fill(value)

def select_option(page, element_key: str, value: str):
    """Find and select an option in a dropdown."""
    locator = findElement(page, element_key)
    locator.select_option(value=value)

def hover_element(page, element_key: str):
    """Find and hover over an element."""
    locator = findElement(page, element_key)
    locator.hover()

# Reusable Workflows

def submit_contact_form(page, name: str, email: str, message: str):
    """Reusable workflow to fill and submit the contact form."""
    fill_element(page, "contact_us.textbox.name", name)
    fill_element(page, "contact_us.textbox.email", email)
    fill_element(page, "contact_us.textbox.message", message)
    click_element(page, "contact_us.button.send")

def submit_quote_form(page, name: str, org: str, email: str, phone: str, service: str, location: str, need: str):
    """Reusable workflow to fill and submit the get a quote form."""
    fill_element(page, "get_a_quote.textbox.your_name", name)
    fill_element(page, "get_a_quote.textbox.organization_name", org)
    fill_element(page, "get_a_quote.textbox.email_address", email)
    fill_element(page, "get_a_quote.textbox.contact_number", phone)
    
    # Try selecting service
    if service:
        select_option(page, "get_a_quote.combobox.performance_engineering_...", service)
        
    fill_element(page, "get_a_quote.textbox.location", location)
    fill_element(page, "get_a_quote.textbox.describe_your_need", need)
    click_element(page, "get_a_quote.button.get_a_quote")
