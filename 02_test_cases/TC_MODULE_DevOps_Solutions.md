# Test Cases: MODULE_DevOps_Solutions | Expert Talk & Blog Carousel

- **Module**: DevOps Solutions Page
- **Target URL**: https://rtctek.com/services/devops-solutions/ (or navigation via header)

---

## Test Case 1: DevOps Speak to Expert Redirection (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the DevOps Solutions page.
- **Steps**:
  1. Scroll down to the consultation banner.
  2. Click `devops_solutions.link.speak_to_our_expert` (Element: Link, Text: "Speak to our expert!")
- **Expected Result**: User is successfully redirected to the Contact Us page or consultation booking scheduler.

---

## Test Case 2: DevOps Page Blog Carousel Controls and Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the DevOps Solutions page at the Blog Carousel.
- **Steps**:
  1. Click `devops_solutions.button.next` (Element: Button, Text/Label: "Next")
     - Verify carousel shifts forward.
  2. Click `devops_solutions.button.previous` (Element: Button, Text/Label: "Previous")
     - Verify carousel shifts back.
  3. Click `devops_solutions.link.cloudnative_automation_for_microservices_at_massive_scale` (Element: Link, Text: "Cloud-Native Automation For Microservices...")
     - Verify full blog article opens.
     - Go back.
  4. Click `devops_solutions.link.content_team` (Element: Link, Text: "Content Team")
     - Verify redirection to Content Team posts archive page.
- **Expected Result**: Carousel slides respond to controls, and article and author links open successfully.

---

## Test Case 3: Layout Responsiveness on Mobile Viewports (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the DevOps Solutions page.
- **Steps**:
  1. Resize screen to mobile width (e.g., 375px).
     - Verify all text, graphics, and bullet points fit within screen margins without horizontal scroll.
     - Verify carousel next/prev buttons are either hidden or styled cleanly for touch layouts.
- **Expected Result**: Layout fits perfectly within narrow screen borders without overflow.
