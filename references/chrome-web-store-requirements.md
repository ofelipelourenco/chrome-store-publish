# Chrome Web Store Requirements Reference

Comprehensive reference for Chrome Web Store policies, technical requirements, and common pitfalls.

## Manifest V3 Mandate

- **MV3 is required.** MV2 extensions are no longer accepted for new submissions.
- Existing MV2 extensions must migrate to MV3 to receive updates.
- Key MV3 changes:
  - Background pages replaced by service workers (`background.service_worker`)
  - `browser_action` and `page_action` merged into `action`
  - Remote code execution prohibited (no `eval()`, no remote scripts)
  - `content_security_policy` is now an object, not a string
  - `web_accessible_resources` requires `matches` or `use_dynamic_url`
  - Declarative Net Request replaces blocking webRequest for request modification
  - Promises supported natively on most `chrome.*` APIs

## Single-Purpose Principle

Every extension must have a **single, clear purpose** that is communicated to the user. Extensions that bundle unrelated features (e.g., a weather extension that also manages tabs) will be rejected.

- The description must clearly convey the purpose.
- All features must relate to the stated purpose.
- Do not combine multiple unrelated utilities into one extension.

## Minimum Permission Policy

Chrome Web Store enforces a **minimum permission** requirement:

- Request only the permissions your extension actively uses.
- Every permission must be justified during submission.
- Reviewers grep your code for matching API calls.
- Unused permissions trigger rejection.
- Prefer `optional_permissions` for features that are not immediately needed.
- Use `activeTab` instead of broad host permissions when possible.

### Permission Categories by Review Scrutiny

**Standard (fast review):**
- `storage`, `alarms`, `activeTab`, `contextMenus`, `notifications`

**Moderate (additional review):**
- `tabs`, `scripting`, `webNavigation`, `clipboardWrite`, `clipboardRead`

**High scrutiny (extended review, extra justification):**
- `<all_urls>`, `*://*/*` (host permissions)
- `webRequest`, `webRequestBlocking` (MV2 only)
- `declarativeNetRequest`
- `cookies`, `history`, `bookmarks`
- `management` (manage other extensions)
- `debugger`
- `downloads`
- `browsingData`

**Triggers manual review:**
- `nativeMessaging`
- `proxy`
- `vpnProvider`
- `desktopCapture`, `tabCapture`

## Host Permission Narrowing

- **Never use `<all_urls>` unless the extension genuinely operates on every website.**
- Narrow to specific domains: `*://*.example.com/*`
- Use `activeTab` for on-demand access to the current tab.
- If you need access to multiple specific sites, list each one explicitly.
- Reviewers will reject broad patterns that do not match actual usage.

## Privacy Policy Requirement

- **Mandatory for any extension that handles user data.** This includes extensions using: `storage`, `cookies`, `tabs` (URL access), `history`, `bookmarks`, `webRequest`, `webNavigation`, any host permissions.
- Must be hosted at a publicly accessible URL.
- Must be linked in the Chrome Web Store developer dashboard.
- Must accurately describe: what data is collected, how it is used, how it is stored, whether it is shared with third parties, how users can request deletion.
- Missing or inaccurate privacy policies cause rejection.

## Character Limits

| Field | Maximum Length |
|-------|---------------|
| Extension name | 45 characters |
| Short description | 132 characters |
| Detailed description | 16,384 characters |

### Name Rules
- Must not be misleading.
- Must not include excessive keywords.
- Must not impersonate another product.
- Must not use "Chrome" or "Google" in the name.
- Must not include version numbers.

### Description Rules
- Must not contain misleading claims.
- Must not reference competing extensions by name.
- Must not use excessive keyword stuffing.
- Must accurately reflect what the extension does.

## Asset Size Requirements

| Asset | Dimensions | Format | Required |
|-------|-----------|--------|----------|
| Extension icon (store) | 128x128 | PNG | Yes |
| Toolbar icon | 16x16, 32x32 | PNG | Yes (in manifest) |
| Screenshot | 1280x800 or 640x400 | PNG/JPEG | Yes (min 1, max 5) |
| Small promotional tile | 440x280 | PNG | Yes |
| Marquee promotional tile | 1400x560 | PNG | No (recommended) |

### Icon Requirements
- Must be 128x128 PNG for the store listing.
- Should be clear and recognizable at small sizes.
- No excessive whitespace or padding.
- No photographs of real people.
- No screenshots as icons.

### Screenshot Requirements
- Must show the extension in action.
- Must accurately represent functionality.
- Should include browser chrome or realistic context.
- No misleading mockups.
- Min 1, max 5 screenshots.

## Common Rejection Reasons

1. **Unused permissions** - Declared permissions with no matching API usage.
2. **Overly broad host permissions** - `<all_urls>` without justification.
3. **Missing privacy policy** - Required if extension handles any user data.
4. **Misleading description** - Description does not match functionality.
5. **Single-purpose violation** - Extension bundles unrelated features.
6. **Remote code execution** - Loading scripts from external servers.
7. **Keyword stuffing** - Excessive keywords in name or description.
8. **Deceptive install flow** - Misleading the user about what the extension does.
9. **Missing permission justifications** - Failing to explain why each permission is needed.
10. **Broken functionality** - Extension does not work as described.
11. **Hardcoded secrets** - API keys or tokens visible in source code.
12. **MV2 submission** - New extensions must be MV3.
13. **Duplicate functionality** - Cloning an existing popular extension without adding value.

## Review Timeline

- **Standard review**: 1-3 business days for simple extensions with standard permissions.
- **Extended review**: 1-2 weeks for extensions requesting high-scrutiny permissions.
- **Manual review**: 2-4 weeks for extensions with sensitive permissions (nativeMessaging, proxy, etc.).
- **Resubmission after rejection**: Review restarts from scratch; address ALL feedback before resubmitting.
- **Updates to published extensions**: Usually faster review (1-3 days) unless new permissions are added.

## Extra-Review Permissions

The following permissions trigger additional review and require detailed justification:

| Permission | Why Extra Review | What to Prepare |
|------------|-----------------|-----------------|
| `<all_urls>` | Access to all websites | Explain exactly which sites and why broad access is needed |
| `webRequest` / `declarativeNetRequest` | Can modify network requests | Explain what is intercepted and why |
| `cookies` | Access to auth tokens | Explain which cookies and why |
| `history` | Access to browsing history | Explain the feature requiring history |
| `bookmarks` | Modify bookmarks | Explain the bookmarks feature |
| `management` | Manage other extensions | Strong justification required |
| `nativeMessaging` | Communicate with native apps | Describe the native app and protocol |
| `proxy` | Route traffic | Explain the proxy use case |
| `desktopCapture` / `tabCapture` | Capture screen/tab | Explain the recording/capture feature |
| `debugger` | Access debugging protocol | Explain the devtools feature |
| `downloads` | Access downloads | Explain why download management is needed |

## Useful Links

- Developer Dashboard: https://chrome.google.com/webstore/devconsole
- Publishing Documentation: https://developer.chrome.com/docs/webstore/publish
- Program Policies: https://developer.chrome.com/docs/webstore/program-policies
- MV3 Migration Guide: https://developer.chrome.com/docs/extensions/develop/migrate/mv2-deprecation-timeline
