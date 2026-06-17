# Test Cases: MODULE_Software_Development | Expert Talk & Blog Carousel

- **Module**: Software Development Page
- **Target URL**: https://rtctek.com/services/software-development/ (or navigation via header)

---

## Test Case 1: Software Development Speak to Expert Redirection (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Software Development page.
- **Steps**:
  1. Scroll down to the consultation section.
  2. Click `software_development.link.speak_to_our_expert` (Element: Link, Text: "Speak to our expert!")
- **Expected Result**: User is successfully redirected to the Contact Us page or consultation booking scheduler.

---

## Test Case 2: Software Development Page Blog Carousel Controls and Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Software Development page at the Blog Carousel.
- **Steps**:
  1. Click `software_development.button.next` (Element: Button, Text/Label: "Next")
     - Verify carousel shifts forward.
  2. Click `software_development.button.previous` (Element: Button, Text/Label: "Previous")
     - Verify carousel shifts back.
  3. Click `software_development.link.preparing_for_outcomebased_accessibility_metrics_the_future_beyond_passfail_compliance` (Element: Link, Text: "Preparing For Outcome-Based Accessibility Metrics...")
     - Verify full blog article opens.
     - Go back.
  4. Click `software_development.link.content_team` (Element: Link, Text: "Content Team")
     - Verify redirection to Content Team posts archive page.
- **Expected Result**: Carousel slides respond to controls, and article and author links open successfully.

---

## Test Case 3: Layout Responsiveness on Mobile Viewports (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the Software Development page.
- **Steps**:
  1. Resize screen to mobile width (e.g., 375px).
     - Verify all text, columns, and list items fit within screen margins without horizontal scroll.
     - Verify carousel next/prev buttons are responsive.
- **Expected Result**: Layout fits perfectly within narrow screen borders without overflow.
