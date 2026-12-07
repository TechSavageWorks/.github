# Inline screenshot galleries for app READMEs

Use this standard for new app repositories and when updating screenshots in an existing README. A reader should be able to see the app without leaving GitHub's repository page. This replaces the older 2×2 gallery convention where it appears in local repository standards; all other project requirements still apply.

1. Keep one large hero image visible near the top when it adds value. Preserve existing branding, hero placement, and section anchors unless the project calls for a change.
2. Under the existing **Screenshots** heading, use a labeled `<details>` panel for each additional screenshot. Its `<summary>` describes the screen or workflow. Clicking that label reveals the full-width image in place. Preserve existing useful captions and order.
3. Use the original checked-in image path, relative to the README. Write meaningful alt text that describes what the screenshot shows. Use real screenshots captured from the app with synthetic or sanitized sample data. Do not expose customer information, credentials, private file paths, or screenshots not already approved for the audience.
4. Do not use tiny screenshot grids as the only view. Do not require clicking a screenshot or opening another page to read it. No JavaScript, iframe, third-party gallery, or new Pages site is needed. GitHub may still link the displayed image to its source; the labeled panel is the in-page control.
5. Do not add a blank gallery, missing image placeholders, or generated mockups to a repo without screenshots. Introduce the gallery when actual, safe images exist. Keep project-specific rules and accessibility requirements.

Use the [copyable README example](templates/README_SCREENSHOTS.md). Before merging, preview the README on GitHub, check that the panels expand in place, and verify every image resolves at the branch head. Try a narrow window and navigate the labels using the keyboard. Gallery-only changes should not touch release metadata, workflows, or app code.

[GitHub reference: collapsed sections](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections)
