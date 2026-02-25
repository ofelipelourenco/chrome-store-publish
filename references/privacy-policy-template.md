# Privacy Policy Template

Replace all `[PLACEHOLDER]` values. Delete any sections that do not apply. Host the final version at a public URL and link it in the Chrome Web Store developer dashboard.

---

# Privacy Policy for [EXTENSION_NAME]

**Last Updated:** [DATE]

## Overview

[EXTENSION_NAME] is a Chrome extension that [BRIEF_DESCRIPTION_OF_PURPOSE]. This privacy policy explains how the extension handles user data.

## Data Collection and Use

### Data We Collect

[DELETE_SECTIONS_THAT_DO_NOT_APPLY]

- **[DATA_TYPE_1, e.g., "Page URLs"]**: [WHY_COLLECTED, e.g., "Used to determine whether to activate extension features on the current page."]. [HOW_STORED, e.g., "Processed locally and not stored."]
- **[DATA_TYPE_2, e.g., "User Preferences"]**: [WHY_COLLECTED, e.g., "Settings you configure in the extension popup."]. [HOW_STORED, e.g., "Stored locally in your browser using chrome.storage.local."]
- **[DATA_TYPE_3, e.g., "Page Content"]**: [WHY_COLLECTED, e.g., "Read from the active page to provide content analysis features."]. [HOW_STORED, e.g., "Processed in memory and discarded after analysis. Never stored or transmitted."]

### Data We Do NOT Collect

This extension does **not** collect, store, or transmit:

- [ITEM_1, e.g., "Personal identification information (name, email, address)"]
- [ITEM_2, e.g., "Browsing history beyond the current active tab"]
- [ITEM_3, e.g., "Passwords or authentication credentials"]
- [ITEM_4, e.g., "Financial or payment information"]
- [ITEM_5, e.g., "Location data"]
- [ITEM_6, e.g., "Data from other browser tabs or windows"]

## Data Storage

[CHOOSE_AND_CUSTOMIZE_ONE_OR_MORE]

- **Local storage only**: All data is stored locally on your device using `chrome.storage.local`. No data is transmitted to external servers. Data persists until you uninstall the extension or clear extension data.
- **Synced storage**: User preferences are stored using `chrome.storage.sync`, which syncs across your Chrome browsers where you are signed in. This uses Google's built-in sync infrastructure. No data is sent to any other service.
- **No persistent storage**: This extension processes data in memory only. No data is stored between sessions.

## Third-Party Services

[IF_NO_THIRD_PARTY_SERVICES]

This extension does not send data to any third-party services. All processing occurs locally on your device.

[IF_THIRD_PARTY_SERVICES_ARE_USED]

This extension communicates with the following third-party services:

- **[SERVICE_NAME, e.g., "OpenAI API"]**: [WHAT_DATA_IS_SENT, e.g., "User-selected text from the active page is sent to generate summaries."]. [DATA_HANDLING, e.g., "Only text explicitly selected by the user is transmitted. No page metadata, URLs, or browsing data is included."]. [LINK_TO_SERVICE_PRIVACY_POLICY, e.g., "See OpenAI's privacy policy: https://openai.com/privacy"]

## Permissions

This extension requests the following browser permissions:

| Permission | Purpose |
|------------|---------|
| [PERMISSION_1, e.g., "`activeTab`"] | [PURPOSE_1, e.g., "Access the current tab only when you click the extension icon"] |
| [PERMISSION_2, e.g., "`storage`"] | [PURPOSE_2, e.g., "Save your preferences locally in the browser"] |
| [PERMISSION_3] | [PURPOSE_3] |

## User Rights

You have the right to:

- **View your data**: Open the extension popup or options page to see all stored settings and data.
- **Delete your data**: Uninstall the extension to remove all locally stored data. Alternatively, clear extension data through Chrome Settings > Extensions > [EXTENSION_NAME] > Details > Clear data.
- **Control the extension**: Disable the extension at any time through `chrome://extensions`.
- **Opt out**: Stop using the extension at any time by disabling or uninstalling it.

[IF_APPLICABLE]

- **Request data deletion**: Contact us at [CONTACT_EMAIL] to request deletion of any data associated with your use of the extension.

## Changes to This Policy

We may update this privacy policy from time to time. Changes will be reflected in the "Last Updated" date at the top of this page. Continued use of the extension after changes constitutes acceptance of the updated policy.

## Children's Privacy

This extension is not directed at children under 13. We do not knowingly collect data from children under 13. If you believe a child has provided data through this extension, please contact us at [CONTACT_EMAIL].

## Contact

If you have questions about this privacy policy or the extension's data practices, contact:

- **Email**: [CONTACT_EMAIL]
- **GitHub**: [GITHUB_REPO_URL]
- **Chrome Web Store**: [STORE_LISTING_URL]

---

*This privacy policy applies to version [VERSION] and later of [EXTENSION_NAME].*
