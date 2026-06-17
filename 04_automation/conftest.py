import os
import json
import base64
import pytest
from playwright.sync_api import sync_playwright

# Store test failures to assist in self-healing
FAILED_ELEMENTS_FILE = "reports/failed_elements.json"

@pytest.fixture(scope="function")
def page():
    with sync_playwright() as p:
        # Launch browser - support headless mode configuration via env
        headless = os.getenv("HEADLESS", "true").lower() == "true"
        browser = p.chromium.launch(headless=headless)
        
        # Create context with standard viewport size
        context = browser.new_page()
        
        # Wrap goto to automatically handle lazy loading and prevent timeouts
        original_goto = context.goto
        def wrapped_goto(url, **kwargs):
            if "wait_until" not in kwargs:
                kwargs["wait_until"] = "domcontentloaded"
            print(f"[conftest] Navigating to {url} with scroll hydration...")
            res = original_goto(url, **kwargs)
            try:
                # Scroll down to bottom to trigger lazy load
                context.evaluate("window.scrollTo(0, document.body.scrollHeight)")
                context.wait_for_timeout(1000)
                # Scroll back to top
                context.evaluate("window.scrollTo(0, 0)")
                context.wait_for_timeout(500)
            except Exception as e:
                print(f"[conftest] Warning during scroll hydration: {e}")
            return res
            
        context.goto = wrapped_goto
        
        # Check if HEALING_URL env var is provided
        healing_url = os.getenv("HEALING_URL")
        if healing_url:
            print(f"[conftest] Self-healing run: Navigating directly to metadata URL: {healing_url}")
            context.goto(healing_url)
            
        yield context
        
        browser.close()

@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    
    # Process only failed test calls
    if rep.when == "call" and rep.failed:
        page_instance = item.funcargs.get("page")
        if page_instance:
            # Create reports directories
            os.makedirs("reports/screenshots", exist_ok=True)
            screenshot_path = f"reports/screenshots/{item.name}.png"
            
            try:
                # Capture screenshot
                page_instance.screenshot(path=screenshot_path)
                
                # Base64 encode for embedding in HTML report
                with open(screenshot_path, "rb") as f:
                    img_data = base64.b64encode(f.read()).decode("utf-8")
                
                # Embed in pytest-html report if plugin is active
                if hasattr(item.config, "_html"):
                    html_plugin = item.config._html
                    extra = getattr(rep, "extra", [])
                    extra.append(html_plugin.extras.html(
                        f'<div style="margin-top:10px;">'
                        f'<p><b>Failure Screenshot (Inline):</b></p>'
                        f'<img src="data:image/png;base64,{img_data}" style="width:600px;border:2px solid red;"/>'
                        f'</div>'
                    ))
                    rep.extra = extra
            except Exception as e:
                print(f"[conftest] Warning: Could not capture failure screenshot: {e}")
                
        # If the failure is a LocatorError, log it for the runner script's healing loop
        excinfo = call.excinfo
        if excinfo:
            exc_val = excinfo.value
            exc_class = excinfo.typename
            
            # Extract failing element key if it is a LocatorError
            if exc_class == "LocatorError" or "LocatorError" in str(exc_class):
                element_key = getattr(exc_val, "element_key", None)
                if not element_key:
                    # Fallback regex search in exception message
                    import re
                    m = re.search(r"Failed to find element key: '([^']+)'", str(exc_val))
                    if m:
                        element_key = m.group(1)
                
                if element_key:
                    # Log the failed element to file
                    os.makedirs("reports", exist_ok=True)
                    failed_data = {}
                    if os.path.exists(FAILED_ELEMENTS_FILE):
                        try:
                            with open(FAILED_ELEMENTS_FILE, "r") as f:
                                failed_data = json.load(f)
                        except:
                            pass
                    
                    failed_data[item.nodeid] = {
                        "element_key": element_key,
                        "test_name": item.name
                    }
                    
                    try:
                        with open(FAILED_ELEMENTS_FILE, "w") as f:
                            json.dump(failed_data, f, indent=2)
                    except Exception as e:
                        print(f"[conftest] Error writing to failed elements log: {e}")
