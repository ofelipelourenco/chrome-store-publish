# Chrome Web Store Asset Guidelines

Design and production guidelines for all store listing images.

## Required Asset Sizes

| Asset | Dimensions | Format | Notes |
|-------|-----------|--------|-------|
| Extension icon | 128x128 | PNG | Also need 16x16 and 48x48 in manifest |
| Small promotional tile | 440x280 | PNG | Shown in search results and category pages |
| Screenshot | 1280x800 or 640x400 | PNG/JPEG | Min 1, max 5. Shown on listing page |

## Optional Asset Sizes

| Asset | Dimensions | Format | Notes |
|-------|-----------|--------|-------|
| Marquee promotional tile | 1400x560 | PNG | Featured placement on CWS homepage |

## Design Principles

### General Guidelines (Google Recommendations)

1. **Use saturated, bold colors** - Vibrant colors stand out in the store. Avoid washed-out or overly muted palettes.
2. **Fill the entire region** - Assets should use the full canvas. No excessive margins or whitespace borders.
3. **Avoid heavy text** - Promotional tiles should be primarily visual. If text is included, keep it to a short tagline (5-7 words max).
4. **Simple, clear composition** - One focal point. Do not cram multiple concepts into a single image.
5. **No screenshots in promotional tiles** - Promo tiles are marketing images, not UI demos. Save UI for screenshots.
6. **Consistent branding** - Use the same color palette and visual language across all assets.
7. **High contrast** - Ensure readability against both light and dark store backgrounds.

### Icon (128x128)

- Should be recognizable at 16x16 (toolbar size).
- Flat or semi-flat design preferred.
- Avoid text in the icon (too small to read at toolbar size).
- Use transparent background or a simple shape.
- No photographs.
- Test visibility on both light and dark backgrounds.

### Small Promotional Tile (440x280)

- This is your primary marketing image in search results.
- Include the extension name or a short tagline.
- Feature the icon or a stylized representation of the extension's purpose.
- Use brand colors prominently.
- No fine detail (displays at various sizes).
- Design at exactly 440x280, do not scale from another size.

### Marquee Promotional Tile (1400x560)

- Only displayed if your extension is featured by Google.
- Wide format requires horizontal composition.
- Place the key visual element in the center (edges may be cropped on some displays).
- Tagline text should be large and readable.
- This is a billboard, not a product screenshot.

### Screenshots (1280x800)

Best practices for effective screenshots:

1. **Show the extension in action** - Demonstrate real functionality, not splash screens.
2. **Use realistic content** - Fill the UI with plausible data, not lorem ipsum.
3. **Include browser chrome** - Show the extension within a browser window mockup for context. This helps users understand where the extension appears (popup, sidebar, in-page).
4. **Annotate key features** - Add callout labels or numbered highlights to draw attention to important features.
5. **Tell a story across screenshots** - Sequence them to walk through a workflow:
   - Screenshot 1: The problem or starting state
   - Screenshot 2: Activating the extension
   - Screenshot 3: The result or key feature
   - Screenshot 4: Settings or customization
   - Screenshot 5: Advanced feature or edge case
6. **Use consistent styling** - Same background color, annotation style, and font across all screenshots.
7. **Avoid sensitive data** - Use dummy data that looks real but contains no actual personal information.

## HTML to PNG Production Process

Generate store assets as HTML pages and capture them as PNG using Playwright. This approach allows version control, easy iteration, and consistent output.

### Prerequisites

```bash
npm install playwright
npx playwright install chromium
```

### Workflow

1. Create an HTML file for each asset at the exact required dimensions.
2. Use inline CSS for self-contained files.
3. Capture with Playwright at exact viewport size.
4. Verify output dimensions match requirements.

### Capture Script Pattern

Create a `capture_assets.js` file:

```javascript
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ASSETS = [
  {
    name: 'small-promo-440x280',
    file: 'promo-small.html',
    width: 440,
    height: 280,
    output: 'small-promo-440x280.png'
  },
  {
    name: 'marquee-1400x560',
    file: 'promo-marquee.html',
    width: 1400,
    height: 560,
    output: 'marquee-1400x560.png'
  },
  {
    name: 'screenshot-1',
    file: 'screenshot-1.html',
    width: 1280,
    height: 800,
    output: 'screenshot-1-1280x800.png'
  }
  // Add more screenshots as needed
];

(async () => {
  const browser = await chromium.launch();

  for (const asset of ASSETS) {
    const page = await browser.newPage();
    await page.setViewportSize({ width: asset.width, height: asset.height });

    const htmlPath = path.resolve(__dirname, asset.file);
    const html = fs.readFileSync(htmlPath, 'utf-8');
    await page.setContent(html, { waitUntil: 'networkidle' });

    const outputPath = path.resolve(__dirname, asset.output);
    await page.screenshot({ path: outputPath, type: 'png' });
    await page.close();

    console.log(`Captured: ${asset.output} (${asset.width}x${asset.height})`);
  }

  await browser.close();
  console.log('All assets captured.');
})();
```

### HTML Template for Small Promotional Tile (440x280)

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    width: 440px;
    height: 280px;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  }
  .container {
    width: 440px;
    height: 280px;
    /* Use extension brand colors */
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: white;
    text-align: center;
    padding: 24px;
  }
  .icon {
    width: 80px;
    height: 80px;
    margin-bottom: 16px;
    /* Replace with actual icon */
    background: rgba(255,255,255,0.2);
    border-radius: 20px;
  }
  .title {
    font-size: 28px;
    font-weight: 700;
    margin-bottom: 8px;
    line-height: 1.2;
  }
  .tagline {
    font-size: 16px;
    opacity: 0.9;
    font-weight: 400;
  }
</style>
</head>
<body>
  <div class="container">
    <div class="icon"></div>
    <div class="title">Extension Name</div>
    <div class="tagline">Short compelling tagline here</div>
  </div>
</body>
</html>
```

### HTML Template for Screenshot with Browser Mockup (1280x800)

```html
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  * { margin: 0; padding: 0; box-sizing: border-box; }
  html, body {
    width: 1280px;
    height: 800px;
    overflow: hidden;
    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
    background: #f0f2f5;
  }
  .slide {
    width: 1280px;
    height: 800px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    padding: 40px;
  }
  .heading {
    font-size: 32px;
    font-weight: 700;
    color: #1a1a2e;
    margin-bottom: 24px;
    text-align: center;
  }
  .browser-frame {
    width: 1000px;
    background: white;
    border-radius: 12px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.15);
    overflow: hidden;
  }
  .browser-toolbar {
    height: 44px;
    background: #e8eaed;
    display: flex;
    align-items: center;
    padding: 0 16px;
    gap: 8px;
  }
  .browser-dot {
    width: 12px;
    height: 12px;
    border-radius: 50%;
    background: #ddd;
  }
  .browser-dot.red { background: #ff5f57; }
  .browser-dot.yellow { background: #febc2e; }
  .browser-dot.green { background: #28c840; }
  .browser-url {
    flex: 1;
    height: 28px;
    background: white;
    border-radius: 14px;
    margin-left: 16px;
    padding: 0 12px;
    font-size: 13px;
    color: #666;
    display: flex;
    align-items: center;
  }
  .browser-content {
    /* This is where you show the extension in action */
    height: 500px;
    padding: 20px;
    position: relative;
  }
  .callout {
    position: absolute;
    background: #4285f4;
    color: white;
    padding: 8px 16px;
    border-radius: 20px;
    font-size: 14px;
    font-weight: 600;
    white-space: nowrap;
  }
</style>
</head>
<body>
  <div class="slide">
    <div class="heading">Feature description in one line</div>
    <div class="browser-frame">
      <div class="browser-toolbar">
        <div class="browser-dot red"></div>
        <div class="browser-dot yellow"></div>
        <div class="browser-dot green"></div>
        <div class="browser-url">example.com</div>
      </div>
      <div class="browser-content">
        <!-- Extension UI mockup goes here -->
      </div>
    </div>
  </div>
</body>
</html>
```

### Verification

After capture, verify dimensions:

```bash
# macOS
sips -g pixelWidth -g pixelHeight *.png

# Linux (ImageMagick)
identify *.png

# Python
python3 -c "
from PIL import Image
import glob
for f in glob.glob('*.png'):
    img = Image.open(f)
    print(f'{f}: {img.size[0]}x{img.size[1]}')
"
```

### File Organization

Recommended directory structure for store assets:

```
store-assets/
  icon-128.png
  small-promo-440x280.png
  marquee-1400x560.png           # optional
  screenshot-1-1280x800.png
  screenshot-2-1280x800.png
  screenshot-3-1280x800.png
  src/
    promo-small.html
    promo-marquee.html
    screenshot-1.html
    screenshot-2.html
    screenshot-3.html
    capture_assets.js
```
