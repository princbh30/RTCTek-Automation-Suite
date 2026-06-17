# Test Cases: MODULE_Services | Services Info Cards & Blog Carousel

- **Module**: Services Page
- **Target URL**: https://rtctek.com/services/

---

## Test Case 1: Services Cards "Find Out More" Navigation (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Services page.
- **Steps**:
  1. Click `services.link.find_out_more` (Element: Link, Text: "Find Out More" - Card 1)
     - Verify navigation to DevOps Solutions details page.
     - Go back.
  2. Click `services.link.find_out_more_2` (Element: Link, Text: "Find Out More" - Card 2)
     - Verify navigation to Quality Assurance details page.
     - Go back.
  3. Click `services.link.find_out_more_3` (Element: Link, Text: "Find Out More" - Card 3)
     - Verify navigation to Software Development details page.
- **Expected Result**: All service information cards redirect to correct detail pages.

---

## Test Case 2: Blog Carousel Controls and Navigation (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Services page and scrolls to the Blog Carousel.
- **Steps**:
  1. Click `services.button.next` (Element: Button, Text/Label: "Next")
     - Verify carousel shifts forward.
  2. Click `services.button.previous` (Element: Button, Text/Label: "Previous")
     - Verify carousel shifts back.
  3. Click `services.link.preparing_for_outcomebased_accessibility_metrics_the_future_beyond_passfail_compliance` (Element: Link, Text: "Preparing For Outcome-Based Accessibility Metrics...")
     - Verify full blog article opens.
     - Go back.
  4. Click `services.link.content_team` (Element: Link, Text: "Content Team")
     - Verify redirection to author archive.
- **Expected Result**: Carousel controls slide the content, and links successfully load respective pages.

---

## Test Case 3: Layout Responsiveness & Carousel Swiping (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the Services page.
- **Steps**:
  1. Change viewport to mobile display.
     - Verify the 3 major service cards stack vertically.
     - Verify the carousel functions correctly on touch/mobile layout.
  2. Swipe the carousel horizontally (touch emulation).
     - Verify slides shift smoothly.
- **Expected Result**: Mobile rendering is responsive, and layout stacks correctly without alignment issues.
