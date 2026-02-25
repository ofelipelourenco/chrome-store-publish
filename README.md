# chrome-store-publish

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Skill-blueviolet)](https://docs.anthropic.com/en/docs/claude-code)

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) skill that prepares any Chrome extension for Chrome Web Store publishing. End-to-end workflow from permission audit to submission-ready package.

## What it does

This skill guides Claude through a **7-phase workflow** that takes any Chrome extension from development to store-ready:

| Phase | What happens |
|-------|-------------|
| **1. Audit** | Reads `manifest.json`, greps codebase for actual API usage, flags unused permissions and secrets |
| **2. Cleanup** | Removes unused permissions, narrows host permissions, ensures MV3 compliance |
| **3. Build** | Creates a clean ZIP with only the files referenced in the manifest |
| **4. Legal** | Generates a privacy policy page from a template, adapted to your extension's data practices |
| **5. Listing** | Writes store name, descriptions, category, and per-permission justifications for Google's review |
| **6. Assets** | Creates promotional images and screenshots as HTML, converts to PNG via Playwright |
| **7. Validation** | Runs a 17-point checklist before submission |

## Installation

Clone this repo into your Claude Code skills directory:

```bash
git clone https://github.com/ofelipelourenco/chrome-store-publish.git ~/.claude/skills/chrome-store-publish
```

Or copy manually:

```bash
# Download and place in skills directory
cp -r chrome-store-publish/ ~/.claude/skills/chrome-store-publish/
```

## Usage

Navigate to your Chrome extension project and use any of these prompts:

```
Publish my extension to the Chrome Web Store
```

```
Audit my extension permissions for Chrome Web Store
```

```
Prepare my Chrome extension for store submission
```

```
Generate store listing and screenshots for my extension
```

The skill activates automatically when it detects intent related to Chrome Web Store publishing.

### Trigger keywords

`publish extension` | `Chrome Web Store` | `store review` | `audit permissions` | `extension ZIP` | `store listing` | `extension privacy policy` | `store screenshots` | `promotional images`

## Files included

| File | Purpose |
|------|---------|
| `SKILL.md` | Main skill definition with the 7-phase workflow |
| `references/chrome-web-store-requirements.md` | MV3 mandate, asset sizes, rejection reasons, character limits |
| `references/permission-justification-templates.md` | Fill-in templates for 15+ Chrome API permissions |
| `references/privacy-policy-template.md` | GDPR-aware privacy policy template with placeholders |
| `references/store-asset-guidelines.md` | Design guidelines, HTML-to-PNG process, screenshot storytelling |
| `scripts/build_extension_zip.py` | Production-grade Python script that auto-detects files from manifest and creates clean ZIP |

## Requirements

- [Claude Code](https://docs.anthropic.com/en/docs/claude-code) CLI
- Python 3.8+ (for the build script)
- [Playwright](https://playwright.dev/) (optional, for HTML-to-PNG screenshot conversion)

## How it works

When invoked, Claude will:

1. **Read your `manifest.json`** and scan your entire extension codebase
2. **Map each declared permission** to actual `chrome.*` API calls in your code
3. **Remove anything unnecessary** and tighten host permissions
4. **Package a clean ZIP** excluding dev files, tests, and documentation
5. **Generate legal pages** (privacy policy, terms) based on your extension's actual data practices
6. **Write compelling store copy** including the exact justifications Google requires for each permission
7. **Create store images** as HTML files and convert them to PNG at the required dimensions
8. **Run a final validation** covering manifest compliance, asset dimensions, and secret detection

All changes require your approval before being applied.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/improvement`)
3. Commit your changes (`git commit -m 'Add improvement'`)
4. Push to the branch (`git push origin feature/improvement`)
5. Open a Pull Request

## License

This project is licensed under the Apache License 2.0 - see the [LICENSE](LICENSE) file for details.
