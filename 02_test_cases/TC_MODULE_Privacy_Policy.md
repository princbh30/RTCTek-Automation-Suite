# Test Cases: MODULE_Privacy_Policy | Policy Content & Links

- **Module**: Privacy Policy Page
- **Target URL**: https://rtctek.com/privacy-policy/

---

## Test Case 1: Privacy Policy Content Redirection Link (Happy Path)
- **Metadata**:
  - Priority: Low
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Privacy Policy page.
- **Steps**:
  1. Scroll through the policy text to find references to the home page.
  2. Click on `privacy_policy.link.round_the_clock_technologies_innovating_for_digital_success_rtctekcom` (Element: Link, Text: "Round The Clock Technologies...")
- **Expected Result**: User is successfully redirected back to the Home page of the website.

---

## Test Case 2: Document Layout and Text Formatting (UI / Usability)
- **Metadata**:
  - Priority: Low
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the Privacy Policy page.
- **Steps**:
  1. Inspect the layout of the document.
  2. Verify that there is clear spacing, paragraph separations, and heading tags (H1, H2, H3) for readable presentation.
- **Expected Result**: Document text is fully readable, with no overlapping characters or broken styling on desktop or mobile sizes.
