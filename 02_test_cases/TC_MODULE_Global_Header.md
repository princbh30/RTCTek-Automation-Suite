# Test Cases: MODULE_Global_Header | Navigation & Navigation Dropdowns

- **Module**: Global Header
- **Target URL**: https://rtctek.com/

---

## Test Case 1: Global Header Page Navigation (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on any page of the RTCTek website (e.g., Home page).
- **Steps**:
  1. Click on `global_header.link.about_us` (Element: Link, Text: "About Us")
     - Verify user is redirected to the "About Us" page.
  2. Click on `global_header.link.services` (Element: Link, Text: "Services")
     - Verify user is redirected to the "Services" page.
  3. Click on `global_header.link.industries` (Element: Link, Text: "Industries")
     - Verify user is redirected to the "Industries" page.
  4. Click on `global_header.link.knowledge_center` (Element: Link, Text: "Knowledge Center")
     - Verify user is redirected to the "Knowledge Center" page.
  5. Click on `global_header.link.get_a_quote` (Element: Link, Text: "Get a Quote")
     - Verify user is redirected to the "Get a Quote" page.
  6. Click on `global_header.link.apply_now` (Element: Link, Text: "Apply Now")
     - Verify user is redirected to the Careers/Apply Now page.
  7. Click on `global_header.link.contact_us` (Element: Link/Button, Text: "Contact Us")
     - Verify user is redirected to the "Contact Us" page.
- **Expected Result**: All header navigation links successfully redirect the user to their respective, correct pages with 200 OK status codes and no broken layouts.

---

## Test Case 2: Services Dropdown Hover & Submenu Navigation (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Home page.
- **Steps**:
  1. Hover cursor over `global_header.link.services` (Element: Link, Text: "Services") to trigger the mega menu/dropdown.
  2. Click on `global_header.link.devops_solutions` (Element: Link, Text: "DevOps Solutions")
     - Verify redirection to DevOps Solutions page.
  3. Hover cursor over `global_header.link.services` again, and click `global_header.link.quality_assurance` (Element: Link, Text: "Quality Assurance")
     - Verify redirection to Quality Assurance page.
  4. Hover cursor over `global_header.link.services` again, and click `global_header.link.software_development` (Element: Link, Text: "Software Development")
     - Verify redirection to Software Development page.
- **Expected Result**: Submenus are correctly displayed upon hover, and all major service category links successfully redirect.

---

## Test Case 3: QA & DevOps Submenu Detailed Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User has hovered over "Services" dropdown to expose submenus.
- **Steps**:
  1. Click on `global_header.link.devops_automation_services` (Element: Link, Text: "DevOps Automation Services")
  2. Click on `global_header.link.devsecops_consulting_services` (Element: Link, Text: "DevSecOps Consulting Services")
  3. Click on `global_header.link.kubernetes_and_containerization` (Element: Link, Text: "Kubernetes and Containerization")
  4. Click on `global_header.link.cicd_automation` (Element: Link, Text: "CI/CD Automation")
  5. Click on `global_header.link.performance_testing` (Element: Link, Text: "Performance Testing")
  6. Click on `global_header.link.accessibility_testing` (Element: Link, Text: "Accessibility Testing")
  7. Click on `global_header.link.usability_testing` (Element: Link, Text: "Usability Testing")
  8. Click on `global_header.link.automation_testing` (Element: Link, Text: "Automation Testing")
  9. Click on `global_header.link.security_testing` (Element: Link, Text: "Security Testing")
  10. Click on `global_header.link.mobile_testing` (Element: Link, Text: "Mobile Testing")
  11. Click on `global_header.link.functional_testing` (Element: Link, Text: "Functional Testing")
  12. Click on `global_header.link.internationalization` (Element: Link, Text: "Internationalization")
- **Expected Result**: All detailed QA and DevOps sub-category links are visible, interactive, and redirect to the correct target sub-pages.

---

## Test Case 4: Software Development Submenu Detailed Links (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User has hovered over "Services" dropdown.
- **Steps**:
  1. Click on `global_header.link.cloud_architecture_and_design` (Element: Link, Text: "Cloud Architecture and Design")
  2. Click on `global_header.link.cloud_security_services` (Element: Link, Text: "Cloud Security Services")
  3. Click on `global_header.link.cloud_migration_services` (Element: Link, Text: "Cloud Migration Services")
  4. Click on `global_header.link.mobile_app_development` (Element: Link, Text: "Mobile App Development")
  5. Click on `global_header.link.web_development` (Element: Link, Text: "Web Development")
  6. Click on `global_header.link.ott_platform_development` (Element: Link, Text: "OTT Platform Development")
  7. Click on `global_header.link.accessibility_remediation` (Element: Link, Text: "Accessibility Remediation")
  8. Click on `global_header.link.enterprise_application_development` (Element: Link, Text: "Enterprise Application Development")
  9. Click on `global_header.link.data_engineering_services` (Element: Link, Text: "Data Engineering Services")
- **Expected Result**: All software development sub-pages open successfully with valid content.

---

## Test Case 5: AI Transformation Submenu Detailed Links (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the website and hovers over the header menu.
- **Steps**:
  1. Click on `global_header.link.ai_transformation_programs` (Element: Link, Text: "AI Transformation Programs")
  2. Click on `global_header.link.ai_coaches_mentors` (Element: Link, Text: "AI Coaches & Mentors")
  3. Click on `global_header.link.specialized_ai_transformation_teams` (Element: Link, Text: "Specialized AI Transformation Teams")
  4. Click on `global_header.link.ai_readiness_assessments` (Element: Link, Text: "AI Readiness Assessments")
  5. Click on `global_header.link.aiaugmented_product_modernization` (Element: Link, Text: "AI-Augmented Product Modernization")
- **Expected Result**: All AI transformation related program pages load correctly.

---

## Test Case 6: Dropdown Menu Edge Cases & Responsiveness (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: UI / Usability
  - Source: UI
- **Preconditions**: User is on the Home page.
- **Steps**:
  1. Hover on `global_header.link.services` to open dropdown, then quickly move cursor away.
     - Verify the dropdown menu collapses immediately and doesn't get stuck open.
  2. Resize browser window to mobile width (e.g., 375px).
     - Verify header menu links are collapsed into a hamburger menu button.
     - Toggle the hamburger menu to ensure all header links (`global_header.link.about_us`, `global_header.link.services`, etc.) are accessible and function properly under mobile layouts.
- **Expected Result**: Dropdown transitions are smooth without flickering, and mobile menu is fully responsive.
