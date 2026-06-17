# Test Cases: MODULE_Home | Core Components, CTA Buttons & Blog Carousel

- **Module**: Home Page
- **Target URL**: https://rtctek.com/

---

## Test Case 1: Hero Section Call-To-Action (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Home page.
- **Steps**:
  1. Click on `home.link.talk_to_our_expert` (Element: Link, Text: "Talk to our expert")
- **Expected Result**: User is successfully redirected to the Contact Us page or consultation booking form.

---

## Test Case 2: Services Section "Read more" Links Navigation (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Home page and scrolls to the Services section.
- **Steps**:
  1. Click on `home.link.read_more` (Element: Link, Text: "Read more" - First Service Card)
     - Verify it navigates to the first service category page.
     - Go back to Home page.
  2. Click on `home.link.read_more_2` (Element: Link, Text: "Read more" - Second Service Card)
     - Verify it navigates to the second service category page.
     - Go back to Home page.
  3. Click on `home.link.read_more_3` (Element: Link, Text: "Read more" - Third Service Card)
     - Verify it navigates to the third service category page.
     - Go back to Home page.
  4. Click on `home.link.read_more_4` (Element: Link, Text: "Read more" - Fourth Service Card)
     - Verify it navigates to the fourth service category page.
     - Go back to Home page.
  5. Click on `home.link.read_more_5` (Element: Link, Text: "Read more" - Fifth Service Card)
     - Verify it navigates to the fifth service category page.
- **Expected Result**: All five "Read more" buttons open the respective service detail pages.

---

## Test Case 3: Blog Carousel Controls and Article Navigation (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Home page and scrolls to the Blog Carousel section.
- **Steps**:
  1. Verify the initial visible article titles in the carousel.
  2. Click `home.button.next` (Element: Button, Text/Label: "Next")
     - Verify the carousel slides to show the next set of articles.
  3. Click `home.button.previous` (Element: Button, Text/Label: "Previous")
     - Verify the carousel slides back to the previous set of articles.
  4. Click on a visible article link, e.g., `home.link.preparing_for_outcomebased_accessibility_metrics_the_future_beyond_passfail_compliance` (Element: Link, Text: "Preparing For Outcome-Based Accessibility Metrics...")
     - Verify redirection to the full blog post page.
     - Go back to Home page.
  5. Click on an author link, e.g., `home.link.content_team` (Element: Link, Text: "Content Team") or `home.link.minesh_upadhyaya` (Element: Link, Text: "Minesh Upadhyaya")
     - Verify redirection to the author profile page / author's blog archive.
- **Expected Result**: Carousel slide navigation works smoothly, and article links and author links successfully redirect to correct pages.

---

## Test Case 4: Consultation Section CTA (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Home page.
- **Steps**:
  1. Scroll to the "Schedule Your Consultation" section.
  2. Click on `home.link.schedule_your_consultation` (Element: Link, Text: "Schedule Your Consultation")
- **Expected Result**: Redirection to contact form or a calendar scheduling page.

---

## Test Case 5: Social Media Redirect Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Home page.
- **Steps**:
  1. Scroll to the bottom social section.
  2. Click on `home.link.linkedin` (Element: Link, Text/Icon: "Linkedin")
     - Verify it opens RTCTek's LinkedIn page in a new browser tab.
- **Expected Result**: Social link redirects to the official RTCTek social page in a new window/tab.

---

## Test Case 6: Blog Carousel Navigation Limits & Touch Swiping (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the Home page at the Blog Carousel section.
- **Steps**:
  1. Repeatedly click `home.button.next` until the end of the carousel is reached.
     - Verify that either the "Next" button gets disabled, or the carousel wraps around to the first item (infinite loop).
  2. Click `home.button.previous` on the initial state of the carousel.
     - Verify that either the "Previous" button is disabled or wraps around to the last items.
  3. (Mobile Device Emulation) Perform horizontal swipe gestures on the carousel area.
     - Verify the carousel slides responsively in response to swipe touch events.
- **Expected Result**: Carousel handles boundary clicks gracefully without layout breaking, and supports touch interactions.
