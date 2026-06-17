# Test Cases: MODULE_Contact_Us | Contact Form, Office Tabs & Info Links

- **Module**: Contact Us Page
- **Target URL**: https://rtctek.com/contact-us/

---

## Test Case 1: Contact Form Happy Path Submission (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Contact Us page.
- **Steps**:
  1. Input "John Doe" into `contact_us.textbox.name` (Element: Textbox, Label: "Name", Placeholder: "Name")
  2. Input "johndoe@example.com" into `contact_us.textbox.email` (Element: Textbox, Label: "Email", Placeholder: "Email")
  3. Input "This is a request to discuss automated QA services." into `contact_us.textbox.message` (Element: Textbox, Label: "Message", Placeholder: "Message")
  4. Click `contact_us.button.send` (Element: Button, Text: "Send")
- **Expected Result**: Form is successfully submitted; a positive status message (e.g. "Your message was sent successfully") is displayed, and input fields are cleared.

---

## Test Case 2: Contact Form Validation (Edge Cases)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Contact Us page.
- **Steps**:
  1. Leave all fields empty and click `contact_us.textbox.name`.
  2. Click `contact_us.button.send` (Element: Button, Text: "Send")
     - Verify HTML5 constraint validation or custom validation message appears (e.g., "Please fill out this field").
  3. Input "John Doe" into `contact_us.textbox.name`.
  4. Input "invalid-email" into `contact_us.textbox.email` (invalid email pattern).
  5. Input "Hello" into `contact_us.textbox.message`.
  6. Click `contact_us.button.send`.
     - Verify validation error message for Email field (e.g., "Please include an '@' in the email address").
- **Expected Result**: Form submission is blocked, and user is presented with specific, clear field validation errors.

---

## Test Case 3: Contact Form Security and Edge Case Inputs (Edge Cases)
- **Metadata**:
  - Priority: High
  - Type: Security / Boundary
  - Source: UI
- **Preconditions**: User is on the Contact Us page.
- **Steps**:
  1. Input a very long name (e.g., 500 characters) into `contact_us.textbox.name`.
  2. Input a valid but complex email "test.name+alias@subdomain.domain.co.uk" into `contact_us.textbox.email`.
  3. Input script tags `<script>alert('xss')</script>` into `contact_us.textbox.message` to check XSS handling.
  4. Click `contact_us.button.send`.
- **Expected Result**: The application does not crash, text is either sanitized or safely encoded, and no client-side scripting execution occurs.

---

## Test Case 4: Office location Tab Switching (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Contact Us page.
- **Steps**:
  1. Click `contact_us.tab.us_headquarter` (Element: Tab, Name: "US Headquarter")
     - Verify US Headquarter details show.
  2. Click `contact_us.tab.india_office` (Element: Tab, Name: "India Office")
     - Verify India Office details show and US details hide.
  3. Click `contact_us.tab.registered_office` (Element: Tab, Name: "Registered office")
     - Verify Registered office details show.
  4. Click `contact_us.tab.canada_office` (Element: Tab, Name: "Canada Office")
     - Verify Canada Office details show.
- **Expected Result**: Selecting each office location tab successfully displays the corresponding address.

---

## Test Case 5: External Links & Map Redirection (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Contact Us page.
- **Steps**:
  1. Click `contact_us.link.infortctekcom` (Element: Link, Text: "info@rtctek.com")
     - Verify mail client opens with info@rtctek.com.
  2. Click `contact_us.link.find_us_on_map` (Element: Link, Text: "Find us on map")
     - Verify redirection to Google Maps or embedded map link in a new tab.
  3. Click `contact_us.link.find_out_more`, `contact_us.link.find_out_more_2`, `contact_us.link.find_out_more_3` (Element: Link, Text: "Find Out More")
     - Verify respective pages load correctly.
- **Expected Result**: External links navigate to their correct web/mail destinations.
