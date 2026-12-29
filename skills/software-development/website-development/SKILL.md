---
name: website-development
description: "Build and maintain websites — structure, content, performance, SEO and accessibility."
version: 1.0.0
platforms: [linux, macos, windows]
metadata:
  elidia:
    tags: [software, website, web, seo, accessibility]
    related_skills: [frontend-development, web-application-development, seo-strategy, technical-writing, software-architecture]
    category: software-development
---

# Website Development

Website development builds and maintains the public-facing web presence: site structure, pages, navigation, content, performance, search visibility and accessibility. A website is successful when visitors and search engines can find, read and use it quickly.

Knowledge-only: no software is required.

## When to Use
- Building or changing a marketing site, blog, documentation site or landing page.
- Improving a site's performance, SEO or accessibility.
- Planning site structure, navigation and URLs.
- Reviewing a site before launch or after a redesign.

Not for: building an interactive web application (use `web-application-development`), or writing the content strategy (use `seo-strategy` / `content-strategy`).

## Procedure
1. Define the site's purpose, audience, key pages and primary actions.
2. Plan the URL structure and navigation so pages are reachable in a few clicks and links stay stable.
3. Choose the rendering approach — static, server-rendered or client-rendered — from the content and update needs.
4. Build semantic HTML with one main heading per page, descriptive titles and meta descriptions.
5. Add structured data, a sitemap and robots rules where search engines should index the site.
6. Optimise images, fonts and scripts; measure loading performance on real connections.
7. Check accessibility: contrast, keyboard navigation, focus order, alt text and form labels.
8. Verify with a crawler or audit tool that every page renders, links resolve and metadata is present.

## Pitfalls
- Content that depends on client-side JavaScript when search engines expect it in the HTML.
- Images and scripts that block first render.
- Duplicate titles or meta descriptions across pages.
- Broken internal links or redirect chains.
- Missing mobile layout and touch targets.
- Tracking scripts that slow the page or leak user data.
- Assuming SEO settings are correct without checking the rendered output.

## Verification
- Every page has a title, meta description and one main heading.
- Internal links resolve and navigation reaches all key pages.
- Performance is measured on mobile and desktop connections.
- Accessibility checks pass for contrast, keyboard and alt text.
- Sitemap, robots rules and canonical URLs are in place.
- Rendered output is checked, not only the source files.
