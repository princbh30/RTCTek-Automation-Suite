# Test Cases: MODULE_Get_a_Quote | Get a Quote Form & Contact Info Links

- **Module**: Get a Quote Page
- **Target URL**: https://rtctek.com/get-a-quote/ (or navigation via header)

---

## Test Case 1: Get a Quote Form Happy Path Submission (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Get a Quote page.
- **Steps**:
  1. Input "Alice Smith" into `get_a_quote.textbox.your_name` (Element: Textbox, Label: "Your name", Placeholder: "Your name")
  2. Input "ACME Corp" into `get_a_quote.textbox.organization_name` (Element: Textbox, Label: "Organization name", Placeholder: "Organization name")
  3. Input "alice.smith@acme.com" into `get_a_quote.textbox.email_address` (Element: Textbox, Label: "Email address*", Placeholder: "Email address*")
  4. Input "+1-555-0199" into `get_a_quote.textbox.contact_number` (Element: Textbox, Label: "Contact number*", Placeholder: "Contact number*")
  5. Select option "Performance engineering" in `get_a_quote.combobox.performance_engineering_...` (Element: Combobox, Label: "Service Dropdown")
  6. Input "New York, USA" into `get_a_quote.textbox.location` (Element: Textbox, Label: "Location", Placeholder: "Location")
  7. Input "We need cloud migration consulting and performance testing." into `get_a_quote.textbox.describe_your_need` (Element: Textbox, Label: "Describe your need", Placeholder: "Describe your need")
  8. Click `get_a_quote.button.get_a_quote` (Element: Button, Text: "Get a quote")
- **Expected Result**: Form submits successfully; success prompt shows, and form is reset.

---

## Test Case 2: Validation of Required Fields (Edge Cases)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Get a Quote page.
- **Steps**:
  1. Input "Alice Smith" into `get_a_quote.textbox.your_name`.
  2. Leave `get_a_quote.textbox.email_address` and `get_a_quote.textbox.contact_number` completely empty.
  3. Click `get_a_quote.button.get_a_quote` (Element: Button, Text: "Get a quote")
- **Expected Result**: Form is blocked from submitting. Inline error warnings appear below the email address and contact number inputs indicating they are required.

---

## Test Case 3: Invalid Email & Contact Number Inputs (Edge Cases)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Get a Quote page.
- **Steps**:
  1. Input "Alice Smith" into `get_a_quote.textbox.your_name`.
  2. Input "not-an-email" into `get_a_quote.textbox.email_address` (Invalid email format).
  3. Input "abcde-phone" into `get_a_quote.textbox.contact_number` (Invalid non-numeric phone characters).
  4. Click `get_a_quote.button.get_a_quote`.
- **Expected Result**: Form validation fails. User receives validation messages indicating invalid format for both email and phone fields.

---

## Test Case 4: Form Double-Submission Prevention (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: Usability / Reliability
  - Source: UI
- **Preconditions**: User is on the Get a Quote page.
- **Steps**:
  1. Fill all form fields with valid inputs.
  2. Double-click or click `get_a_quote.button.get_a_quote` in very rapid succession.
- **Expected Result**: The form disables the submit button or displays a loading indicator immediately after the first click, preventing double submission of the data.

---

## Test Case 5: External Links Redirections (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Get a Quote page.
- **Steps**:
  1. Click `get_a_quote.link.infortctekcom` (Element: Link, Text: "info@rtctek.com")
     - Verify mail app opens.
  2. Click `get_a_quote.link.linkedin` (Element: Link, Text: "Linkedin")
     - Verify LinkedIn page loads.
  3. Click `get_a_quote.link.instagram` (Element: Link, Text: "Instagram")
     - Verify Instagram page loads.
- **Expected Result**: Contact info mail link and social media redirect links open successfully.
