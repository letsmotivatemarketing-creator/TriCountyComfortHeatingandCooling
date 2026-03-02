# How to Generate 4K Screenshots

You have **3 options** to generate professional 4K screenshots of the Precision Climate Solutions website:

---

## Option 1: Use Playwright (RECOMMENDED - Easiest)

### Step 1: Install Playwright
```bash
pip install playwright
playwright install chromium
```

### Step 2: Run the script
```bash
python screenshot_playwright.py
```

**Pros:**
- Easy to install
- Reliable screenshots
- Generates both viewport and full-page versions
- Works on all platforms

---

## Option 2: Use Selenium

### Step 1: Install Selenium
```bash
pip install selenium
```

### Step 2: Run the script
```bash
python generate_screenshots.py
```

**Note:** Selenium will automatically download ChromeDriver if needed.

---

## Option 3: Manual Screenshots (No Installation Required)

### Using Chrome/Edge DevTools:

1. **Open the HTML file** in Chrome or Edge browser
2. **Open DevTools** (Press `F12`)
3. **Toggle Device Toolbar** (Press `Ctrl+Shift+M` or `Cmd+Shift+M`)
4. **Set Custom Dimensions:**
   - Click "Responsive" dropdown
   - Select "Edit..."
   - Add custom device:
     - Width: `3840`
     - Height: `2160`
     - Device pixel ratio: `1`
5. **Take Screenshot:**
   - Open Command Menu (`Ctrl+Shift+P` or `Cmd+Shift+P`)
   - Type: "Capture screenshot"
   - Choose "Capture screenshot" or "Capture full size screenshot"

### Using Firefox:

1. **Open HTML file** in Firefox
2. **Open Developer Tools** (`F12`)
3. **Click Responsive Design Mode** (`Ctrl+Shift+M`)
4. **Set dimensions** to `3840 x 2160`
5. **Click camera icon** to take screenshot

---

## What You'll Get

### 8 Pages Total:

1. **Homepage** (`01-homepage.png`)
   - Hero section with CTAs, services grid, testimonials

2. **Service Area - Dublin** (`02-service-area-dublin.png`)
   - Local targeting, map, Dublin-specific content

3. **AC Repair Service** (`03-ac-repair-service.png`)
   - Service details, pricing, process steps

4. **Maintenance Plans** (`04-maintenance-plans.png`)
   - 3 tiered pricing plans (Silver/Gold/Platinum)

5. **Financing** (`05-financing.png`)
   - Payment options, 0% APR offers

6. **Technician Bio** (`06-technician-bio.png`)
   - Michael Turner's profile and reviews

7. **Customer Reviews** (`07-customer-reviews.png`)
   - 4.9★ rating, review listings

8. **Emergency Service** (`08-emergency-service.png`)
   - 24/7 emergency messaging and form

---

## Screenshot Specifications

- **Resolution:** 3840 × 2160 (4K)
- **Aspect Ratio:** 16:9
- **Format:** PNG
- **Device Scale:** 1x (no retina scaling)
- **Browser:** Chrome/Chromium recommended

---

## Troubleshooting

### "Module not found" error:
Make sure you installed the required package:
```bash
pip install playwright
# or
pip install selenium
```

### Screenshots look blurry:
- Ensure device scale factor is set to 1
- Check viewport dimensions are exactly 3840x2160
- Use PNG format, not JPEG

### Pages not loading:
- Make sure you're running the script from the website directory
- Check that all HTML files exist
- Try opening the HTML files in a browser first to verify they work

---

## Output Location

Screenshots will be saved in:
```
./screenshots/
```

Each page will have:
- `[name].png` - Above-the-fold view (viewport only)
- `[name]-full-page.png` - Complete scrollable page

---

## Need Help?

If you encounter issues:
1. Make sure you're in the correct directory
2. Check that all HTML files are present
3. Verify Python is installed (`python --version`)
4. Try the manual screenshot method using browser DevTools

---

**Tip:** The automated scripts (Playwright/Selenium) will generate both viewport and full-page screenshots automatically, giving you flexibility in choosing which to use!
