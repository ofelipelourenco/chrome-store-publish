---
name: chrome-store-publish
description: >
  Prepare any Chrome extension for Chrome Web Store publishing. Complete end-to-end workflow
  from audit to submission. Use when user wants to publish, submit, or release a Chrome
  extension, or needs help with store review, manifest optimization, permission audit,
  privacy policy, extension packaging, store screenshots, or promotional images. Triggers:
  "publish extension", "Chrome Web Store", "store review", "audit permissions", "extension ZIP",
  "store listing", "extension privacy policy", "store screenshots", "promotional images".
---

# Chrome Web Store Publishing Workflow

End-to-end skill for preparing and submitting a Chrome extension. Follow phases sequentially.
Reference files in `references/` for detailed requirements and templates.

## Phase 1: Audit

Goal: Understand what the extension does, what it declares, and what it actually uses.

### Steps

1. **Read manifest.json** - Extract: `manifest_version`, `name`, `version`, `permissions`, `optional_permissions`, `host_permissions`, `content_scripts`, `background`, `action`, `icons`, `web_accessible_resources`.

2. **Map declared permissions to actual usage** - For each permission in `permissions[]`, grep the entire codebase for the corresponding `chrome.*` API:
   - `storage` -> `chrome.storage`
   - `tabs` -> `chrome.tabs`
   - `alarms` -> `chrome.alarms`
   - `activeTab` -> verify content script injection or `chrome.scripting.executeScript`
   - `scripting` -> `chrome.scripting`
   - `notifications` -> `chrome.notifications`
   - `webNavigation` -> `chrome.webNavigation`
   - `webRequest` -> `chrome.webRequest`
   - `cookies` -> `chrome.cookies`
   - `clipboardWrite` / `clipboardRead` -> `navigator.clipboard` or `document.execCommand`
   - `downloads` -> `chrome.downloads`
   - `bookmarks` -> `chrome.bookmarks`
   - `history` -> `chrome.history`
   Flag any permission with zero matching API calls as **unused**.

3. **Audit host_permissions** - For each host pattern, grep for `fetch(`, `XMLHttpRequest`, `chrome.tabs.sendMessage`, or content script `matches`. Flag overly broad wildcards (`<all_urls>`, `*://*/*`).

4. **Scan for sensitive data** - Grep for API keys, tokens, secrets, hardcoded credentials. Check for `.env` files or config files that should not ship.

5. **Identify unnecessary files** - List files NOT referenced by manifest (background, content_scripts, popup, icons, web_accessible_resources). Flag: READMEs, test files, build configs, source maps, `.git/`, `node_modules/`.

6. **Output audit report** - Table format: Permission | API Usage Found | Verdict (KEEP/REMOVE/NARROW).

## Phase 2: Cleanup

Goal: Minimize permissions and ensure manifest compliance.

### Steps

1. **Remove unused permissions** from `permissions[]`. Move rarely-used ones to `optional_permissions[]` where possible.

2. **Narrow wildcard host_permissions** - Replace `<all_urls>` or `*://*/*` with specific domains actually used: `*://*.example.com/*`.

3. **Update manifest description** - Must not contain the word "auto" without explicit consent framing. Must not imply the extension acts without user knowledge. Keep under 132 chars.

4. **Verify Manifest V3** - `manifest_version` must be `3`. If MV2, guide migration:
   - `background.scripts` -> `background.service_worker`
   - `browser_action`/`page_action` -> `action`
   - `chrome.browserAction` -> `chrome.action`
   - `content_security_policy` string -> object with `extension_pages`
   - `web_accessible_resources` array of strings -> array of objects with `resources` + `matches`

5. **Verify icons** - Must have PNG icons at 16, 48, 128px. Verify files exist and are actual PNGs (check magic bytes or file command).

6. **Bump version** if needed - Semantic versioning. CWS requires a higher version than previously uploaded.

## Phase 3: Build

Goal: Create a clean, reproducible ZIP package.

### Steps

1. **Create `build.sh`** at the extension root:
   ```bash
   #!/usr/bin/env bash
   set -euo pipefail
   VERSION=$(python3 -c "import json; print(json.load(open('manifest.json'))['version'])")
   ZIP_NAME="extension-v${VERSION}.zip"
   # Use the Python build script for reliable file detection
   python3 path/to/build_extension_zip.py . --output "$ZIP_NAME"
   echo "Built: $ZIP_NAME"
   ```

2. **Run the build script** at `scripts/build_extension_zip.py` (see file). It reads manifest.json, auto-detects all referenced files, excludes dev artifacts, and creates a versioned ZIP.

3. **Add to .gitignore**:
   ```
   extension-v*.zip
   *.zip
   ```

4. **Verify ZIP contents** - Unzip to temp dir, confirm manifest.json is at root level, all declared files present, no dev artifacts included.

## Phase 4: Legal

Goal: Create legally required pages and link them in manifest.

### Steps

1. **Analyze data access** - From Phase 1 audit, determine:
   - What data the extension reads (DOM content, URLs, cookies, browsing history)
   - What data it stores (chrome.storage, localStorage)
   - What data it transmits (fetch calls to external services)
   - What third-party services receive data (analytics, APIs, LLMs)

2. **Create privacy policy** - Use `references/privacy-policy-template.md`. Fill all `[PLACEHOLDERS]`. Must cover:
   - What is collected
   - What is NOT collected
   - How data is stored
   - Third-party services
   - User rights
   - Contact information
   Host as a public page (GitHub Pages, dedicated route, or standalone HTML).

3. **Create terms of service** (optional but recommended) - Standard terms covering: usage rights, disclaimers, limitation of liability.

4. **Update manifest.json** - Ensure no placeholder URLs remain for `homepage_url` or any developer links.

5. **Verify legal URLs are live** - Fetch each URL and confirm 200 status.

## Phase 5: Listing

Goal: Prepare all store listing text optimized for discovery and approval.

### Steps

1. **Generate store listing content**:
   - **Name**: Max 45 characters. Clear, descriptive, no keyword stuffing.
   - **Short description**: Max 132 characters. One compelling sentence.
   - **Detailed description**: Max 16,384 characters. Structure:
     - What it does (1-2 sentences)
     - Key features (bullet list)
     - How to use (numbered steps)
     - Privacy commitment (1 sentence)
     - Support/feedback link
   - **Category**: Choose from CWS categories (Productivity, Developer Tools, Social & Communication, etc.)

2. **Save as `STORE_LISTING.md`** in extension root.

3. **Generate permission justifications** - For EVERY permission, write a user-facing justification explaining WHY the extension needs it and WHAT it does with it. Use `references/permission-justification-templates.md` as starting point. Save as `PERMISSION_JUSTIFICATIONS.md`.

4. **Review for policy compliance**:
   - No misleading claims
   - No mention of competing extensions by name
   - No excessive keyword repetition
   - Description matches actual functionality

## Phase 6: Assets

Goal: Create all required and optional store images.

### Sizes

| Asset | Size | Required |
|-------|------|----------|
| Extension icon | 128x128 PNG | Yes |
| Screenshot | 1280x800 or 640x400 | Yes (1-5) |
| Small promo tile | 440x280 PNG | Yes |
| Marquee promo | 1400x560 PNG | No |

### Process

See `references/store-asset-guidelines.md` for full design guidelines.

1. **Generate HTML templates** for each asset at required dimensions.
2. **Capture as PNG** using Playwright:
   ```bash
   npx playwright install chromium
   node capture.js  # script that opens HTML and screenshots
   ```
3. **Verify dimensions** of each output PNG.
4. **Screenshots should show real extension UI** - Use browser mockup frames, show the extension popup or content script in action with realistic content.

### Quick Playwright capture script pattern

```javascript
const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage();
  await page.setViewportSize({ width: WIDTH, height: HEIGHT });
  await page.setContent(HTML_STRING);
  await page.screenshot({ path: 'output.png' });
  await browser.close();
})();
```

## Phase 7: Validation

Goal: Final pre-submission checklist. Every item must pass.

### Checklist

- [ ] `manifest_version` is `3`
- [ ] Every permission in `permissions[]` has matching API usage in code
- [ ] No wildcard host_permissions (`<all_urls>`, `*://*/*`) unless absolutely justified
- [ ] No hardcoded secrets, API keys, or tokens in shipped code
- [ ] Privacy policy URL is live and returns 200
- [ ] Privacy policy accurately describes data practices
- [ ] ZIP contains manifest.json at root level
- [ ] ZIP contains no dev artifacts (README, .git, node_modules, tests, source maps)
- [ ] All icon files (16, 48, 128 PNG) exist and are valid
- [ ] At least 1 screenshot at correct dimensions (1280x800 or 640x400)
- [ ] Small promo tile exists (440x280)
- [ ] Store name is <= 45 characters
- [ ] Short description is <= 132 characters
- [ ] Extension loads without errors in `chrome://extensions` developer mode
- [ ] All declared content scripts match intended URLs only
- [ ] `PERMISSION_JUSTIFICATIONS.md` covers every permission
- [ ] Version number is higher than any previously published version

### If validation fails

Fix each failing item, rebuild ZIP, and re-run this checklist. Do not submit until all items pass.

## Quick Reference

| Document | Location |
|----------|----------|
| CWS Requirements | `references/chrome-web-store-requirements.md` |
| Permission Templates | `references/permission-justification-templates.md` |
| Privacy Policy Template | `references/privacy-policy-template.md` |
| Asset Guidelines | `references/store-asset-guidelines.md` |
| Build Script | `scripts/build_extension_zip.py` |
