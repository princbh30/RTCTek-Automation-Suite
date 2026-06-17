# Test Cases: MODULE_Blogs | Blog List, Lazy Loading & Article Navigation

- **Module**: Blogs Page
- **Target URL**: https://rtctek.com/blog/ (or navigation via header/footer)

---

## Test Case 1: Blog Post Navigation (Happy Path)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Blogs page.
- **Steps**:
  1. Click on `blogs.link.selfhealing_test_automation_reducing_maintenance_with_ai` (Element: Link, Text: "Self-Healing Test Automation: Reducing Maintenance with AI")
     - Verify navigation to the full blog post detail page.
     - Go back.
  2. Click on the first `blogs.link.read_more` (Element: Link, Text: "Read More")
     - Verify navigation to the first blog post detail page.
- **Expected Result**: Blog posts open correctly, showing full body content, comments section, and metadata.

---

## Test Case 2: Blog List Lazy Loading / Pagination (Functional)
- **Metadata**:
  - Priority: High
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Blogs page and scrolls to the bottom of the list.
- **Steps**:
  1. Observe the list of currently visible blog posts.
  2. Click `blogs.button.load_more` (Element: Button, Text: "Load More", ID: "#load-more-btn")
     - Verify new blog posts are loaded dynamically (without full page refresh) and appended below existing posts.
- **Expected Result**: Lazy loading works dynamically, appending next batch of blog posts.

---

## Test Case 3: Metadata Filters - Author and Date Archives (Functional)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Blogs page.
- **Steps**:
  1. Click `blogs.link.content_team` (Element: Link, Text: "Content Team")
     - Verify redirection to archive page listing posts authored by "Content Team".
     - Go back.
  2. Click `blogs.link.may_1_2026` (Element: Link, Text: "May 1, 2026")
     - Verify redirection to the monthly archive page for May 2026.
- **Expected Result**: Archival filter links successfully redirect to matching filtered listings.

---

## Test Case 4: Load More Exhaustion & Error States (Edge Cases)
- **Metadata**:
  - Priority: Medium
  - Type: Functional
  - Source: UI
- **Preconditions**: User is on the Blogs page.
- **Steps**:
  1. Keep clicking `blogs.button.load_more` repeatedly until all database posts are loaded.
     - Verify the "Load More" button is either hidden, disabled, or replaced with a message like "No more posts available".
  2. Simulate network disconnect while clicking `blogs.button.load_more`.
     - Verify that an error message (e.g. "Failed to load posts. Please try again.") displays and the button remains clickable to retry.
- **Expected Result**: Page handles blog feed exhaustion and network failures gracefully.
