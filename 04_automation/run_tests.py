#!/usr/bin/env python3
import os
import sys
import json
import argparse
import subprocess
from datetime import datetime

LOCATORS_FILE = "03_locators/locators.json"
FAILED_ELEMENTS_FILE = "reports/failed_elements.json"

def get_element_url(element_key):
    """Look up the absolute URL for a given element key in locators.json."""
    if not os.path.exists(LOCATORS_FILE):
        print(f"[run_tests] Warning: {LOCATORS_FILE} not found.")
        return None
        
    try:
        with open(LOCATORS_FILE, "r") as f:
            locators = json.load(f)
        if element_key in locators:
            return locators[element_key].get("url")
    except Exception as e:
        print(f"[run_tests] Error reading locators.json: {e}")
        
    return None

def main():
    parser = argparse.ArgumentParser(description="RTCTek Resilient Test Runner & Orchestrator")
    parser.add_argument("-n", "--workers", default="auto", help="Number of concurrent workers (default: auto)")
    args = parser.parse_args()

    # Create reports directory
    os.makedirs("reports", exist_ok=True)

    # 1. Generate unique timestamp for execution run
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_path = f"reports/report_{timestamp}.html"
    print(f"[run_tests] Starting execution run at timestamp: {timestamp}")
    print(f"[run_tests] Consolidated report will be saved to: {report_path}")

    # Clean up previous failed elements logs
    if os.path.exists(FAILED_ELEMENTS_FILE):
        try:
            os.remove(FAILED_ELEMENTS_FILE)
        except Exception as e:
            print(f"[run_tests] Warning: Could not clean up failed elements file: {e}")

    pytest_cmd = [
        sys.executable, "-m", "pytest",
        "04_automation/",
        "-n", args.workers,
        f"--html={report_path}",
        "--self-contained-html"
    ]
    print(f"[run_tests] Running main test execution: {' '.join(pytest_cmd)}")
    main_result = subprocess.run(pytest_cmd)

    # If all tests passed, we are done
    if main_result.returncode == 0:
        print(f"[run_tests] Success! All tests passed on first run. Consolidated report at {report_path}")
        sys.exit(0)

    print(f"[run_tests] Initial execution finished with failures (exit code: {main_result.returncode})")

    # 3. Enter the self-healing verification loop if failed elements were logged
    healed_tests = []
    if os.path.exists(FAILED_ELEMENTS_FILE):
        try:
            with open(FAILED_ELEMENTS_FILE, "r") as f:
                failed_tests = json.load(f)
        except Exception as e:
            print(f"[run_tests] Error reading failed elements file: {e}")
            failed_tests = {}

        if failed_tests:
            print(f"[run_tests] Found {len(failed_tests)} test failures associated with locator errors.")
            print("[run_tests] Starting self-healing loop to re-run failing tests individually...")
            
            for nodeid, details in failed_tests.items():
                element_key = details.get("element_key")
                test_name = details.get("test_name")
                print(f"\n[run_tests] Processing failure in test '{test_name}' ({nodeid}) on element '{element_key}'")
                
                # Metadata-driven navigation: read url from locators.json
                url = get_element_url(element_key)
                if not url:
                    print(f"[run_tests] Warning: URL not found in locators.json for '{element_key}'. Using default.")
                    url = "https://rtctek.com/"

                # Set HEALING_URL for conftest metadata-driven navigation
                env = os.environ.copy()
                env["HEALING_URL"] = url
                
                heal_cmd = [sys.executable, "-m", "pytest", nodeid]
                print(f"[run_tests] Re-running '{nodeid}' individually at URL '{url}'...")
                
                heal_result = subprocess.run(heal_cmd, env=env)
                
                if heal_result.returncode == 0:
                    print(f"[run_tests] HEALED: Test '{test_name}' passed on individual re-run at URL '{url}'")
                    healed_tests.append(nodeid)
                else:
                    print(f"[run_tests] FAILED: Test '{test_name}' still failed on individual re-run.")
        else:
            print("[run_tests] No locator-specific errors logged in failed_elements.json.")
    else:
        print("[run_tests] No failed_elements.json file was created. Failures might be functional/assertion failures rather than locators.")

    # 4. Compile final report if healing occurred
    if healed_tests:
        print(f"\n[run_tests] Self-healing summary: {len(healed_tests)} tests were successfully healed!")
        print(f"[run_tests] Re-running the entire suite to compile the final consolidated report at {report_path}...")
        
        # Reset failed elements file before compiling final run
        if os.path.exists(FAILED_ELEMENTS_FILE):
            try:
                os.remove(FAILED_ELEMENTS_FILE)
            except:
                pass
                
        final_result = subprocess.run(pytest_cmd)
        if final_result.returncode == 0:
            print(f"[run_tests] Success! Final consolidated report is 100% green: {report_path}")
            sys.exit(0)
        else:
            print(f"[run_tests] Final run still had failures (exit code: {final_result.returncode}). Report at {report_path}")
            sys.exit(final_result.returncode)
    else:
        print(f"\n[run_tests] Self-healing summary: No tests were healed. Consolidated report contains failures: {report_path}")
        sys.exit(main_result.returncode)

if __name__ == "__main__":
    main()
