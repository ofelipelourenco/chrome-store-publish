#!/usr/bin/env python3
"""
Build a Chrome extension ZIP for Chrome Web Store submission.

Reads manifest.json to auto-detect all referenced files (background service worker,
content scripts, popup HTML/JS/CSS, icons, web accessible resources), parses HTML
files for additional referenced assets, excludes development artifacts, and creates
a versioned ZIP ready for upload.

Usage:
    python3 build_extension_zip.py <extension_dir> [--output NAME] [--dry-run]

Examples:
    python3 build_extension_zip.py .
    python3 build_extension_zip.py ./my-extension --dry-run
    python3 build_extension_zip.py ./my-extension --output my-ext-v1.2.0.zip
"""

import argparse
import json
import os
import re
import sys
import zipfile
from pathlib import Path
from typing import Set


# Patterns to always exclude from the ZIP
EXCLUDE_PATTERNS = {
    # Version control
    ".git",
    ".gitignore",
    ".gitattributes",
    # Documentation
    "README.md",
    "README",
    "CHANGELOG.md",
    "CONTRIBUTING.md",
    "LICENSE.md",
    "STORE_LISTING.md",
    "PERMISSION_JUSTIFICATIONS.md",
    # Build and config
    "build.sh",
    "Makefile",
    "package.json",
    "package-lock.json",
    "yarn.lock",
    "pnpm-lock.yaml",
    "node_modules",
    "tsconfig.json",
    "jsconfig.json",
    "webpack.config.js",
    "vite.config.js",
    "rollup.config.js",
    "esbuild.config.js",
    ".babelrc",
    ".eslintrc",
    ".eslintrc.json",
    ".eslintrc.js",
    ".prettierrc",
    ".prettierrc.json",
    ".editorconfig",
    # IDE
    ".vscode",
    ".idea",
    "*.code-workspace",
    # OS artifacts
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
    # Test files
    "test",
    "tests",
    "__tests__",
    "spec",
    "*.test.js",
    "*.spec.js",
    "*.test.ts",
    "*.spec.ts",
    "jest.config.js",
    "jest.config.ts",
    # Source maps
    "*.map",
    "*.js.map",
    "*.css.map",
    # Build artifacts and backups
    "dist",
    "build",
    "*.zip",
    "*.bak",
    "*.orig",
    "*.swp",
    "*.swo",
    "*~",
    # Store assets (not part of extension)
    "store-assets",
    "screenshots",
    "promo",
    # Environment and secrets
    ".env",
    ".env.local",
    ".env.development",
    ".env.production",
    "*.pem",
    "*.key",
    # Python
    "__pycache__",
    "*.pyc",
    "*.pyo",
    # Misc
    ".planning",
    "_archived",
}

# File extensions to always exclude
EXCLUDE_EXTENSIONS = {
    ".md",
    ".sh",
    ".py",
    ".ts",  # TypeScript source (should be compiled)
    ".tsx",
    ".map",
    ".log",
    ".bak",
    ".orig",
    ".swp",
}


def load_manifest(ext_dir: Path) -> dict:
    """Load and parse manifest.json from the extension directory."""
    manifest_path = ext_dir / "manifest.json"
    if not manifest_path.exists():
        print(f"ERROR: manifest.json not found in {ext_dir}", file=sys.stderr)
        sys.exit(1)
    with open(manifest_path, "r", encoding="utf-8") as f:
        return json.load(f)


def extract_manifest_files(manifest: dict, ext_dir: Path) -> Set[str]:
    """Extract all file paths referenced in manifest.json."""
    files = set()
    files.add("manifest.json")

    # Icons
    icons = manifest.get("icons", {})
    for size, path in icons.items():
        files.add(path)

    # Action (popup, icons)
    action = manifest.get("action", {})
    if "default_popup" in action:
        files.add(action["default_popup"])
    if "default_icon" in action:
        icon = action["default_icon"]
        if isinstance(icon, str):
            files.add(icon)
        elif isinstance(icon, dict):
            for size, path in icon.items():
                files.add(path)

    # Background service worker
    background = manifest.get("background", {})
    if "service_worker" in background:
        files.add(background["service_worker"])
    # MV2 fallback
    if "scripts" in background:
        for script in background["scripts"]:
            files.add(script)
    if "page" in background:
        files.add(background["page"])

    # Content scripts
    content_scripts = manifest.get("content_scripts", [])
    for cs in content_scripts:
        for js_file in cs.get("js", []):
            files.add(js_file)
        for css_file in cs.get("css", []):
            files.add(css_file)

    # Web accessible resources
    war = manifest.get("web_accessible_resources", [])
    for entry in war:
        if isinstance(entry, str):
            # MV2 format
            files.add(entry)
        elif isinstance(entry, dict):
            # MV3 format
            for resource in entry.get("resources", []):
                # Handle glob patterns by resolving them
                if "*" in resource:
                    resolved = resolve_glob(ext_dir, resource)
                    files.update(resolved)
                else:
                    files.add(resource)

    # Options page
    if "options_page" in manifest:
        files.add(manifest["options_page"])
    if "options_ui" in manifest:
        options_ui = manifest["options_ui"]
        if "page" in options_ui:
            files.add(options_ui["page"])

    # DevTools page
    if "devtools_page" in manifest:
        files.add(manifest["devtools_page"])

    # Side panel
    side_panel = manifest.get("side_panel", {})
    if "default_path" in side_panel:
        files.add(side_panel["default_path"])

    # Chrome URL overrides
    overrides = manifest.get("chrome_url_overrides", {})
    for key, page in overrides.items():
        files.add(page)

    return files


def resolve_glob(ext_dir: Path, pattern: str) -> Set[str]:
    """Resolve a glob pattern relative to the extension directory."""
    import fnmatch

    files = set()
    for root, dirs, filenames in os.walk(ext_dir):
        # Skip excluded directories
        dirs[:] = [d for d in dirs if d not in EXCLUDE_PATTERNS and not d.startswith(".")]
        for filename in filenames:
            rel_path = os.path.relpath(os.path.join(root, filename), ext_dir)
            rel_path = rel_path.replace(os.sep, "/")
            if fnmatch.fnmatch(rel_path, pattern):
                files.add(rel_path)
    return files


def parse_html_references(html_path: Path, ext_dir: Path) -> Set[str]:
    """Parse an HTML file and extract referenced JS, CSS, and image files."""
    files = set()
    if not html_path.exists():
        return files

    try:
        content = html_path.read_text(encoding="utf-8")
    except (UnicodeDecodeError, OSError):
        return files

    html_dir = html_path.parent

    # Match src="..." and href="..." attributes
    patterns = [
        r'src=["\']([^"\']+)["\']',
        r'href=["\']([^"\']+)["\']',
    ]

    for pattern in patterns:
        for match in re.finditer(pattern, content):
            ref = match.group(1)
            # Skip external URLs and data URIs
            if ref.startswith(("http://", "https://", "data:", "chrome://", "#", "mailto:")):
                continue
            # Resolve relative to the HTML file's directory
            resolved = (html_dir / ref).resolve()
            try:
                rel_path = str(resolved.relative_to(ext_dir.resolve()))
                rel_path = rel_path.replace(os.sep, "/")
                if (ext_dir / rel_path).exists():
                    files.add(rel_path)
            except ValueError:
                # Path is outside extension directory
                pass

    return files


def collect_all_files(manifest: dict, ext_dir: Path) -> Set[str]:
    """Collect all files that should be included in the ZIP."""
    files = extract_manifest_files(manifest, ext_dir)

    # Parse HTML files for additional references
    html_files = [f for f in list(files) if f.endswith(".html")]
    for html_file in html_files:
        html_path = ext_dir / html_file
        referenced = parse_html_references(html_path, ext_dir)
        files.update(referenced)

    # Also scan any JS files that might dynamically reference other files
    # (e.g., chrome.runtime.getURL calls)
    js_files = [f for f in list(files) if f.endswith(".js")]
    for js_file in js_files:
        js_path = ext_dir / js_file
        if js_path.exists():
            try:
                content = js_path.read_text(encoding="utf-8")
                # Find chrome.runtime.getURL('...') references
                for match in re.finditer(r'chrome\.runtime\.getURL\(["\']([^"\']+)["\']\)', content):
                    ref = match.group(1)
                    if (ext_dir / ref).exists():
                        files.add(ref)
                # Find import/require references
                for match in re.finditer(r'(?:import|require)\s*\(?["\']\.?/?([^"\']+)["\']', content):
                    ref = match.group(1)
                    # Try with and without .js extension
                    for candidate in [ref, ref + ".js"]:
                        if (ext_dir / candidate).exists():
                            files.add(candidate)
            except (UnicodeDecodeError, OSError):
                pass

    # Include _locales directory if it exists (for i18n)
    locales_dir = ext_dir / "_locales"
    if locales_dir.exists():
        for root, dirs, filenames in os.walk(locales_dir):
            for filename in filenames:
                rel_path = os.path.relpath(os.path.join(root, filename), ext_dir)
                files.add(rel_path.replace(os.sep, "/"))

    return files


def should_exclude(filepath: str) -> bool:
    """Check if a file should be excluded based on patterns."""
    parts = Path(filepath).parts
    name = Path(filepath).name
    suffix = Path(filepath).suffix

    # Check directory components
    for part in parts:
        if part in EXCLUDE_PATTERNS:
            return True
        if part.startswith(".") and part != ".":
            return True

    # Check filename against exclude patterns
    if name in EXCLUDE_PATTERNS:
        return True

    # Check extension
    if suffix in EXCLUDE_EXTENSIONS:
        return True

    # Check wildcard patterns
    import fnmatch
    for pattern in EXCLUDE_PATTERNS:
        if "*" in pattern and fnmatch.fnmatch(name, pattern):
            return True

    return False


def validate_files(files: Set[str], ext_dir: Path) -> tuple:
    """Validate that all referenced files exist. Returns (existing, missing)."""
    existing = set()
    missing = set()
    for f in files:
        full_path = ext_dir / f
        if full_path.exists() and full_path.is_file():
            existing.add(f)
        else:
            missing.add(f)
    return existing, missing


def create_zip(files: Set[str], ext_dir: Path, output_path: Path) -> None:
    """Create a ZIP file containing the specified files."""
    with zipfile.ZipFile(output_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for filepath in sorted(files):
            full_path = ext_dir / filepath
            zf.write(full_path, filepath)


def format_size(size_bytes: int) -> str:
    """Format file size in human-readable form."""
    if size_bytes < 1024:
        return f"{size_bytes} B"
    elif size_bytes < 1024 * 1024:
        return f"{size_bytes / 1024:.1f} KB"
    else:
        return f"{size_bytes / (1024 * 1024):.1f} MB"


def main():
    parser = argparse.ArgumentParser(
        description="Build a Chrome extension ZIP for Chrome Web Store submission.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s .                           Build from current directory
  %(prog)s ./my-extension --dry-run    Preview what would be included
  %(prog)s . --output custom-name.zip  Custom output filename
        """,
    )
    parser.add_argument(
        "extension_dir",
        type=str,
        help="Path to the extension directory containing manifest.json",
    )
    parser.add_argument(
        "--output",
        "-o",
        type=str,
        default=None,
        help="Output ZIP filename (default: extension-v{version}.zip)",
    )
    parser.add_argument(
        "--dry-run",
        "-n",
        action="store_true",
        help="Show what would be included without creating the ZIP",
    )
    args = parser.parse_args()

    ext_dir = Path(args.extension_dir).resolve()
    if not ext_dir.is_dir():
        print(f"ERROR: {ext_dir} is not a directory", file=sys.stderr)
        sys.exit(1)

    # Load manifest
    manifest = load_manifest(ext_dir)
    version = manifest.get("version", "0.0.0")
    name = manifest.get("name", "extension")
    mv = manifest.get("manifest_version", "?")

    print(f"Extension: {name}")
    print(f"Version:   {version}")
    print(f"Manifest:  V{mv}")
    print(f"Directory: {ext_dir}")
    print()

    if mv != 3:
        print(f"WARNING: manifest_version is {mv}, Chrome Web Store requires 3", file=sys.stderr)

    # Collect files
    all_files = collect_all_files(manifest, ext_dir)

    # Filter out excluded files
    included = set()
    excluded_by_pattern = set()
    for f in all_files:
        if should_exclude(f):
            excluded_by_pattern.add(f)
        else:
            included.add(f)

    # Validate
    existing, missing = validate_files(included, ext_dir)

    # Print summary
    print("=" * 60)
    print("FILES TO INCLUDE")
    print("=" * 60)
    total_size = 0
    for f in sorted(existing):
        size = (ext_dir / f).stat().st_size
        total_size += size
        print(f"  {format_size(size):>10}  {f}")
    print(f"\n  Total: {len(existing)} files, {format_size(total_size)}")

    if excluded_by_pattern:
        print(f"\n{'=' * 60}")
        print("EXCLUDED BY PATTERN")
        print("=" * 60)
        for f in sorted(excluded_by_pattern):
            print(f"  SKIP  {f}")

    if missing:
        print(f"\n{'=' * 60}")
        print("MISSING FILES (referenced in manifest but not found)")
        print("=" * 60)
        for f in sorted(missing):
            print(f"  MISS  {f}")
        print(f"\nWARNING: {len(missing)} referenced file(s) not found", file=sys.stderr)

    # Check for common issues
    print(f"\n{'=' * 60}")
    print("CHECKS")
    print("=" * 60)

    checks_passed = True

    # Check manifest.json is included
    if "manifest.json" in existing:
        print("  PASS  manifest.json present")
    else:
        print("  FAIL  manifest.json missing!")
        checks_passed = False

    # Check icons
    icons = manifest.get("icons", {})
    for size in ["16", "48", "128"]:
        if size in icons:
            icon_path = icons[size]
            if icon_path in existing:
                print(f"  PASS  Icon {size}x{size}: {icon_path}")
            else:
                print(f"  FAIL  Icon {size}x{size}: {icon_path} not found")
                checks_passed = False
        else:
            if size == "128":
                print(f"  FAIL  Icon {size}x{size} not declared (required for store)")
                checks_passed = False
            else:
                print(f"  WARN  Icon {size}x{size} not declared")

    # Check no secrets
    secret_patterns = [
        (r'["\']sk-[a-zA-Z0-9]{20,}["\']', "OpenAI API key"),
        (r'["\']AIza[a-zA-Z0-9_-]{35}["\']', "Google API key"),
        (r'["\']ghp_[a-zA-Z0-9]{36}["\']', "GitHub token"),
        (r'["\']xox[bpsar]-[a-zA-Z0-9-]+["\']', "Slack token"),
    ]
    secrets_found = False
    for f in existing:
        if f.endswith((".js", ".json", ".html")):
            try:
                content = (ext_dir / f).read_text(encoding="utf-8")
                for pattern, label in secret_patterns:
                    if re.search(pattern, content):
                        print(f"  FAIL  Possible {label} in {f}")
                        secrets_found = True
                        checks_passed = False
            except (UnicodeDecodeError, OSError):
                pass

    if not secrets_found:
        print("  PASS  No obvious secrets detected")

    # Check for source maps
    maps_in_zip = [f for f in existing if f.endswith(".map")]
    if maps_in_zip:
        print(f"  WARN  {len(maps_in_zip)} source map(s) included")
    else:
        print("  PASS  No source maps included")

    print()

    if args.dry_run:
        print("DRY RUN: No ZIP created.")
        sys.exit(0 if checks_passed else 1)

    # Determine output path
    if args.output:
        output_name = args.output
    else:
        safe_name = re.sub(r"[^a-zA-Z0-9_-]", "-", name.lower()).strip("-")
        output_name = f"{safe_name}-v{version}.zip"

    output_path = ext_dir / output_name

    # Create ZIP
    create_zip(existing, ext_dir, output_path)
    zip_size = output_path.stat().st_size
    print(f"Created: {output_path}")
    print(f"Size:    {format_size(zip_size)}")
    print(f"Files:   {len(existing)}")

    if not checks_passed:
        print("\nWARNING: Some checks failed. Review before submitting.", file=sys.stderr)
        sys.exit(1)

    print("\nReady for Chrome Web Store upload.")


if __name__ == "__main__":
    main()
