# Permission Justification Templates

Use these templates when filling out permission justifications for the Chrome Web Store developer dashboard. Replace all `[PLACEHOLDER]` values with specifics from the extension.

Each justification must answer: **What does the extension do with this permission, and why can it not function without it?**

---

## storage

> This extension uses `chrome.storage` to persist [USER_PREFERENCES_OR_DATA] locally on the user's device. Specifically, it stores [LIST_WHAT_IS_STORED, e.g., "user settings, saved filters, and cached UI state"]. This data never leaves the user's browser. Without this permission, the extension would lose all user preferences between browser sessions, requiring manual reconfiguration each time.

## tabs

> This extension uses `chrome.tabs` to [SPECIFIC_TABS_USAGE, e.g., "detect the URL of the active tab to determine whether to activate its features"]. It accesses [SPECIFIC_TAB_PROPERTIES, e.g., "tab URL and title"] to [PURPOSE, e.g., "match against user-configured site rules"]. The extension does not access tab content, only metadata needed for [FEATURE_NAME].

## alarms

> This extension uses `chrome.alarms` to [SPECIFIC_ALARM_USAGE, e.g., "schedule periodic checks for new content every 30 minutes"]. The alarm triggers [WHAT_HAPPENS, e.g., "a background fetch to the user's configured data source"]. Without alarms, the extension could not provide [FEATURE, e.g., "timely notifications about new content"] without the user manually triggering updates.

## activeTab

> This extension uses `activeTab` to access the current tab's content only when the user explicitly [TRIGGER_ACTION, e.g., "clicks the extension icon in the toolbar"]. This grants temporary access to the active tab for [PURPOSE, e.g., "reading the page content to extract relevant information"]. No access is granted until the user initiates the action. This is used instead of broad host permissions to minimize data access.

## scripting

> This extension uses `chrome.scripting` to [SPECIFIC_SCRIPTING_USAGE, e.g., "inject a content script into the active tab when the user clicks the extension icon"]. The injected script [WHAT_IT_DOES, e.g., "modifies the page layout according to user preferences"]. Scripts are only injected on [TARGET_PAGES, e.g., "pages matching the user's configured domains"] and only when [TRIGGER, e.g., "explicitly triggered by the user"].

## notifications

> This extension uses `chrome.notifications` to [SPECIFIC_NOTIFICATION_USAGE, e.g., "alert the user when a monitored event occurs"]. Notifications are displayed for [WHAT_EVENTS, e.g., "new replies to tracked threads, price drops on watched items"]. The user can control notification frequency in the extension settings. Without this permission, the extension could not proactively inform the user of [EVENT_TYPE].

## clipboardWrite

> This extension uses clipboard write access to [SPECIFIC_CLIPBOARD_USAGE, e.g., "copy generated text to the clipboard when the user clicks the Copy button"]. The clipboard is only written to when the user explicitly [TRIGGER, e.g., "clicks a copy button within the extension popup"]. No clipboard data is read or transmitted. This enables [USER_BENEFIT, e.g., "quick transfer of generated content to other applications"].

## clipboardRead

> This extension uses clipboard read access to [SPECIFIC_CLIPBOARD_USAGE, e.g., "paste content from the clipboard into the extension's input field when the user clicks Paste"]. Clipboard content is only read when the user explicitly [TRIGGER, e.g., "initiates a paste action"]. The read data is [WHAT_HAPPENS, e.g., "processed locally and never transmitted to any external service"]. Without this permission, users would need to manually type content instead of pasting.

## webNavigation

> This extension uses `chrome.webNavigation` to [SPECIFIC_USAGE, e.g., "detect when a page finishes loading to inject UI modifications"]. Specifically, it listens for [EVENTS, e.g., "onCompleted events on pages matching the user's configured domains"]. This is necessary because [REASON, e.g., "content scripts need to re-run after single-page app navigation events that do not trigger normal page loads"].

## webRequest / declarativeNetRequest

> This extension uses [API_NAME] to [SPECIFIC_USAGE, e.g., "modify request headers to add authentication tokens for the user's configured API endpoint"]. It intercepts requests to [SPECIFIC_URLS, e.g., "api.example.com only"] to [PURPOSE, e.g., "append the user's API key so that authenticated content loads correctly"]. No requests to other domains are intercepted or modified. Without this permission, the extension could not [FEATURE, e.g., "authenticate API requests transparently"].

## downloads

> This extension uses `chrome.downloads` to [SPECIFIC_USAGE, e.g., "save exported data files to the user's Downloads folder"]. Downloads are initiated only when the user explicitly [TRIGGER, e.g., "clicks the Export button in the extension popup"]. The downloaded files contain [CONTENT_TYPE, e.g., "the user's saved data in JSON format"]. Without this permission, users would need to manually copy and save data.

## bookmarks

> This extension uses `chrome.bookmarks` to [SPECIFIC_USAGE, e.g., "organize bookmarks into folders based on user-defined categories"]. It [READ_OR_WRITE, e.g., "reads existing bookmarks to display them in a custom interface and creates new bookmark folders when the user requests organization"]. Bookmarks are never deleted without explicit user confirmation. This permission is core to the extension's purpose of [PURPOSE].

## history

> This extension uses `chrome.history` to [SPECIFIC_USAGE, e.g., "display the user's recently visited pages in a searchable interface"]. It accesses [SPECIFIC_DATA, e.g., "page URLs and visit timestamps from the last 7 days"]. History data is [DATA_HANDLING, e.g., "processed locally and never transmitted to any server"]. Without this permission, the extension could not provide [FEATURE, e.g., "quick access to recently visited pages with advanced search"].

## cookies

> This extension uses `chrome.cookies` to [SPECIFIC_USAGE, e.g., "read the authentication cookie from example.com to maintain the user's login state"]. It accesses cookies only from [SPECIFIC_DOMAINS, e.g., "the user's configured service domain"]. Cookie data is [DATA_HANDLING, e.g., "used locally to authenticate API requests and is never stored or transmitted elsewhere"]. Without this permission, the extension could not [FEATURE, e.g., "automatically authenticate with the user's existing session"].

## Host Permissions (Specific Domain)

> This extension requires access to [DOMAIN, e.g., "*://*.example.com/*"] to [SPECIFIC_USAGE, e.g., "inject a content script that modifies the page layout for improved readability"]. The content script [WHAT_IT_DOES, e.g., "adds a sidebar with user notes and highlights user-selected text"]. This permission is limited to [DOMAIN] because the extension's functionality is specific to that website. No data from these pages is transmitted to external servers.

## Host Permissions (Multiple Specific Domains)

> This extension requires access to [LIST_DOMAINS] to [SPECIFIC_USAGE, e.g., "provide consistent functionality across the user's configured platforms"]. Each domain is needed because [REASON_PER_DOMAIN, e.g., "the extension aggregates content from multiple social media platforms the user has connected"]. Access is limited to these specific domains. The extension does not access any other websites.

## Host Permissions (Broad / `<all_urls>`)

> This extension requires broad host access because [STRONG_JUSTIFICATION, e.g., "it functions as a universal page annotation tool that must operate on any website the user visits"]. The extension [WHAT_IT_DOES_ON_ANY_PAGE, e.g., "injects a floating toolbar that allows the user to highlight text, add notes, and save clippings from any page"]. The user explicitly activates the extension on each page via [TRIGGER, e.g., "clicking the toolbar icon"]. No page data is collected or transmitted without the user's explicit action. Broad access is necessary because the extension cannot predict which websites the user will want to annotate.

---

## Writing Tips

1. **Be specific** - Name the exact API methods used (e.g., `chrome.tabs.query`, not just "tabs API").
2. **Explain the user trigger** - Most justifications should include how the user initiates the action.
3. **Address data handling** - State whether data stays local or is transmitted.
4. **Justify the scope** - If requesting broad access, explain why narrower access is insufficient.
5. **Connect to functionality** - Tie each permission to a specific user-facing feature.
6. **Keep it concise** - Reviewers read many justifications. 2-4 sentences is ideal.
