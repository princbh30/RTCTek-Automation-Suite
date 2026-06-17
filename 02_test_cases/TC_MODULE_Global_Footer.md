# Test Cases: MODULE_Global_Footer | Footer Links, Office Location Tabs & Social Links

- **Module**: Global Footer
- **Target URL**: https://rtctek.com/

---

## Test Case 1: Footer Navigation Links Navigation (Happy Path)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on any page, scrolled to the bottom (Global Footer).
- **Steps**:
  1. Click `global_footer.link.know_more` (Element: Link, Text: "Know More")
     - Verify correct page redirection.
  2. Click `global_footer.link.cloud_solutions` (Element: Link, Text: "Cloud Solutions")
     - Verify correct page redirection.
  3. Click `global_footer.link.quality_assurance` (Element: Link, Text: "Quality Assurance")
     - Verify correct page redirection.
  4. Click `global_footer.link.software_development` (Element: Link, Text: "Software Development")
     - Verify correct page redirection.
  5. Click `global_footer.link.contact_us` (Element: Link, Text: "Contact Us")
     - Verify correct page redirection.
  6. Click `global_footer.link.blog` (Element: Link, Text: "Blog")
     - Verify correct page redirection.
  7. Click `global_footer.link.apply_now` (Element: Link, Text: "Apply Now")
     - Verify correct page redirection.
  8. Click `global_footer.link.get_a_quote` (Element: Link, Text: "Get a Quote")
     - Verify correct page redirection.
  9. Click `global_footer.link.privacy_policy` (Element: Link, Text: "Privacy Policy")
     - Verify correct page redirection.
- **Expected Result**: Footer navigation links function correctly and navigate to their respective destinations.

---

## Test Case 2: Office Location Tab Switching (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is at the Global Footer section.
- **Steps**:
  1. Click `global_footer.tab.usa_headquarter` (Element: Tab, Name: "USA Headquarter")
     - Verify USA Headquarter address details are shown.
  2. Click `global_footer.tab.usa_office` (Element: Tab, Name: "USA Office")
     - Verify USA Office address details are shown and USA Headquarter details are hidden.
  3. Click `global_footer.tab.noida_office` (Element: Tab, Name: "Noida Office")
     - Verify Noida Office address details are shown and USA details are hidden.
  4. Click `global_footer.tab.delhi_office` (Element: Tab, Name: "Delhi Office")
     - Verify Delhi Office address details are shown.
  5. Click `global_footer.tab.canada_office` (Element: Tab, Name: "Canada Office")
     - Verify Canada Office address details are shown.
- **Expected Result**: Clicking each office tab updates the visible address pane and toggles the active styling state of the clicked tab.

---

## Test Case 3: Contact Email and Social Media Redirects (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is at the Global Footer section.
- **Steps**:
  1. Click `global_footer.link.enquiriesrtctekcom` (Element: Link, Text: "enquiries@rtctek.com")
     - Verify the link opens the user's default email client with a "mailto:enquiries@rtctek.com" scheme.
  2. Click `global_footer.link.linkedin` (Element: Link, Text: "Linkedin")
     - Verify LinkedIn page loads in a new tab.
  3. Click `global_footer.link.instagram` (Element: Link, Text: "Instagram")
     - Verify Instagram page loads in a new tab.
  4. Click `global_footer.link.facebook` (Element: Link, Text: "Facebook")
     - Verify Facebook page loads in a new tab.
  5. Click `global_footer.link.twitter` (Element: Link, Text: "Twitter")
     - Verify Twitter/X page loads in a new tab.
- **Expected Result**: Mail link opens default mail client and all social media links successfully redirect to official profiles in new tabs.

---

## Test Case 4: Tab Toggling and Layout Responsiveness (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is at the Global Footer section.
- **Steps**:
  1. Rapidly click through all the office location tabs: `global_footer.tab.usa_headquarter`, `global_footer.tab.usa_office`, `global_footer.tab.noida_office`, `global_footer.tab.delhi_office`, `global_footer.tab.canada_office` within a short duration.
     - Verify that the tab switching animation or state change does not glitch, freeze, or display multiple addresses concurrently.
  2. Resize screen to mobile width (e.g., 375px).
     - Verify footer layout shifts to a single column layout where link columns stack vertically.
     - Verify that the office tabs are readable and clickable on small screen sizes.
- **Expected Result**: Location tabs respond correctly to rapid interaction, and footer columns stack neatly on mobile screens without overflow.
