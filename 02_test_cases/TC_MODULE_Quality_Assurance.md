# Test Cases: MODULE_Quality_Assurance | Brand Assurance, Expert Talk & Blog Carousel

- **Module**: Quality Assurance Page
- **Target URL**: https://rtctek.com/services/quality-assurance/

---

## Test Case 1: Brand Assurance & Expert Talk Redirections (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Quality Assurance page.
- **Steps**:
  1. Click `quality_assurance.button.brand_assurance` (Element: Button, Text: "Brand Assurance")
     - Verify navigation to Brand Assurance details or anchor scroll.
  2. Scroll to the consultation section and click `quality_assurance.link.speak_to_our_expert` (Element: Link, Text: "Speak to our expert!")
     - Verify navigation to consultation booking/Contact form.
- **Expected Result**: Both CTA buttons correctly redirect the user or trigger target actions.

---

## Test Case 2: QA Page Blog Carousel Controls and Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Quality Assurance page at the Blog Carousel.
- **Steps**:
  1. Click `quality_assurance.button.next` (Element: Button, Text/Label: "Next")
     - Verify carousel shifts forward.
  2. Click `quality_assurance.button.previous` (Element: Button, Text/Label: "Previous")
     - Verify carousel shifts back.
  3. Click `quality_assurance.link.selfhealing_test_automation_reducing_maintenance_with_ai` (Element: Link, Text: "Self-Healing Test Automation: Reducing Maintenance...")
     - Verify full blog article opens.
     - Go back.
  4. Click `quality_assurance.link.minesh_upadhyaya` (Element: Link, Text: "Minesh Upadhyaya")
     - Verify redirection to author posts archive page.
- **Expected Result**: Carousel slides respond to controls, and article and author links open successfully.

---

## Test Case 3: Layout Stability Under Resize (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the Quality Assurance page.
- **Steps**:
  1. Resize screen to tablet width (e.g., 768px).
     - Verify all QA services sections, columns, and icons adapt to tablet grid structure without misalignment.
  2. Resize screen to mobile width (e.g., 375px).
     - Verify layout stacks vertically and text remains fully legible.
- **Expected Result**: Page layout is responsive and free of overlap/misalignment at common responsive breakpoints.
