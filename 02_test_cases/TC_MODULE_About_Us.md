# Test Cases: MODULE_About_Us | Contact CTA, Info Cards & Blog Carousel

- **Module**: About Us Page
- **Target URL**: https://rtctek.com/about-us/ (or navigation via header)

---

## Test Case 1: Contact Us and Expert Consultation Redirections (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the About Us page.
- **Steps**:
  1. Click `about_us.link.contact_us` (Element: Link, Text: "Contact Us")
     - Verify navigation to Contact Us page.
     - Go back to About Us page.
  2. Scroll down to the consultation section and click `about_us.link.speak_to_our_expert` (Element: Link, Text: "Speak to our expert!")
     - Verify navigation to consultation booking/Contact form.
- **Expected Result**: Both CTA buttons correctly redirect the user.

---

## Test Case 2: Information Cards "Find Out More" Links Navigation (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the About Us page.
- **Steps**:
  1. Click `about_us.link.find_out_more` (Element: Link, Text: "Find Out More" - First Card)
     - Verify redirection to the respective detail page.
     - Go back.
  2. Click `about_us.link.find_out_more_2` (Element: Link, Text: "Find Out More" - Second Card)
     - Verify redirection to the respective detail page.
     - Go back.
  3. Click `about_us.link.find_out_more_3` (Element: Link, Text: "Find Out More" - Third Card)
     - Verify redirection to the respective detail page.
- **Expected Result**: All three "Find Out More" links successfully redirect to correct sub-pages.

---

## Test Case 3: Blog Carousel Controls and Article Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the About Us page and scrolls to the Blog Carousel.
- **Steps**:
  1. Click `about_us.button.next` (Element: Button, Text/Label: "Next")
     - Verify the carousel shifts to the next set of posts.
  2. Click `about_us.button.previous` (Element: Button, Text/Label: "Previous")
     - Verify the carousel shifts back.
  3. Click `about_us.link.preparing_for_outcomebased_accessibility_metrics_the_future_beyond_passfail_compliance` (Element: Link, Text: "Preparing For Outcome-Based Accessibility Metrics...")
     - Verify redirection to full blog article page.
     - Go back.
  4. Click `about_us.link.content_team` (Element: Link, Text: "Content Team")
     - Verify redirection to Content Team posts archive page.
- **Expected Result**: Carousel slides respond to controls, and article and author links open successfully.

---

## Test Case 4: Carousel Fast Clicks and Responsiveness (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the About Us page at the Blog Carousel.
- **Steps**:
  1. Perform rapid sequential clicks on `about_us.button.next` (5-10 clicks).
     - Verify the carousel animates smoothly and updates data without layout overlaps or freezing.
  2. Click `about_us.button.previous` when the carousel is at the initial slide.
     - Verify the carousel handles boundary behavior (e.g. disabled state or wrapping).
- **Expected Result**: Carousel remains stable and responsive under rapid interaction and boundaries.
