# Precision Climate Solutions - HVAC Website

Professional HVAC company website for Precision Climate Solutions, serving Columbus, Ohio and surrounding areas.

## 📋 Overview

This is a complete, professional HVAC service business website featuring:
- 8 fully-designed pages
- Modern, clean design
- Deep navy blue (#0f1c3f), white, and orange (#ff6b35) color scheme
- Desktop-optimized layout (1400px max-width)
- Professional typography using Inter font
- Realistic business content for a $3-5M HVAC service company

## 🌐 Pages Included

1. **Homepage** (`index.html`)
   - Hero section with strong CTAs
   - Service overview cards
   - Customer testimonials
   - Financing banner
   - Service areas

2. **Service Area - Dublin** (`service-area-dublin.html`)
   - Local targeting with Dublin-specific content
   - Service statistics
   - Local testimonial
   - Interactive map visualization
   - Complete service list

3. **AC Repair Service Page** (`ac-repair.html`)
   - Common AC problems
   - 3-step repair process
   - Before/After comparison
   - Why choose us section
   - Sidebar with CTA and service info

4. **Maintenance Plans** (`maintenance-plans.html`)
   - 3 tiered pricing plans (Silver, Gold, Platinum)
   - Benefits of maintenance
   - What's included in tune-ups
   - Customer testimonial
   - FAQ section

5. **Financing** (`financing.html`)
   - 0% APR promotional offer
   - Payment examples with real numbers
   - Why finance section
   - Partner logos
   - How it works process
   - FAQ

6. **Technician Bio** (`technician-bio.html`)
   - Professional profile for Michael Turner
   - Certifications and experience
   - Customer reviews
   - Request technician CTA

7. **Customer Reviews** (`reviews.html`)
   - 4.9 star rating overview
   - Rating distribution breakdown
   - 8+ detailed customer reviews
   - Filter options
   - Verified customer badges

8. **Emergency Service** (`emergency-service.html`)
   - 24/7 availability messaging
   - Emergency service promise
   - When to call for emergency
   - How emergency service works
   - Emergency request form

## 🎨 Design Features

- **Color Palette:**
  - Primary Navy: #0f1c3f
  - Secondary Navy: #1a2d5f
  - Accent Orange: #ff6b35
  - Light backgrounds: #f8f9fa
  - White: #fff

- **Typography:**
  - Font Family: Inter (Google Fonts)
  - Headings: 700-800 weight
  - Body: 400-600 weight

- **Components:**
  - Professional header with top bar
  - Sticky navigation
  - Hero sections with overlays
  - Card-based layouts
  - Form elements
  - Badge components
  - Star ratings
  - Testimonial cards
  - Process steps
  - Pricing tables

## 📱 How to Use

### Viewing the Website

1. Open any HTML file in a modern web browser
2. All pages are interconnected with navigation
3. Recommended browsers: Chrome, Firefox, Safari, Edge

### Taking Screenshots

For 4K desktop screenshots at 16:9 ratio:

1. **Using Browser DevTools:**
   - Press F12 to open DevTools
   - Toggle device toolbar (Ctrl+Shift+M / Cmd+Shift+M)
   - Set custom dimensions: 3840 x 2160 (4K) or 1920 x 1080 (Full HD)
   - Capture screenshot using browser's screenshot feature

2. **Using Puppeteer/Playwright:**
   ```javascript
   const puppeteer = require('puppeteer');
   
   (async () => {
     const browser = await puppeteer.launch();
     const page = await browser.newPage();
     await page.setViewport({ width: 3840, height: 2160 });
     await page.goto('file:///path/to/index.html');
     await page.screenshot({ 
       path: 'homepage-screenshot.png',
       fullPage: true 
     });
     await browser.close();
   })();
   ```

3. **Using Online Tools:**
   - Upload to a web server
   - Use screenshot.guru, screenshotmachine.com, or similar services
   - Set resolution to 3840x2160 or 1920x1080

## 📞 Contact Information

**Company:** Precision Climate Solutions  
**Phone:** (614) 555-0427  
**Service Areas:** Columbus, Dublin, Westerville, Hilliard, Powell, Gahanna, Upper Arlington  
**Rating:** 4.9 stars (1,284 reviews)

## 🛠️ Customization

To customize for a different business:

1. Replace company name in all HTML files
2. Update phone number (search for "614-555-0427")
3. Change service areas
4. Update testimonials with real customer reviews
5. Modify colors in CSS files
6. Replace placeholder images/SVGs with real photos

## 📄 File Structure

```
precision-climate-solutions/
├── index.html
├── service-area-dublin.html
├── ac-repair.html
├── maintenance-plans.html
├── financing.html
├── technician-bio.html
├── reviews.html
├── emergency-service.html
├── README.md
└── css/
    ├── styles.css (main styles)
    ├── service-area.css
    ├── service-page.css
    ├── maintenance.css
    ├── financing.css
    ├── technician.css
    ├── reviews.css
    └── emergency.css
```

## ✨ Key Features

- ✅ Fully responsive desktop layout
- ✅ Professional business design
- ✅ SEO-friendly structure
- ✅ Clear calls-to-action throughout
- ✅ Trust-building elements (reviews, certifications, guarantees)
- ✅ No external dependencies (except Google Fonts)
- ✅ Clean, semantic HTML5
- ✅ Modern CSS3 with gradients and animations
- ✅ Ready for screenshots or deployment

## 📸 Screenshot Tips

For the most realistic screenshots:
- Use full viewport height captures
- Ensure all images/SVGs are loaded
- Consider taking screenshots of different scroll positions
- Include both above-the-fold and full-page captures
- Use browser zoom at 100%

---

**Created:** 2024  
**License:** For demonstration and portfolio use
