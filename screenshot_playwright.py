"""
Screenshot Generator using Playwright (Easier Setup)
Generates 4K (3840x2160) desktop screenshots
"""

import os
import asyncio
from pathlib import Path

try:
    from playwright.async_api import async_playwright
except ImportError:
    print("ERROR: Playwright not installed.")
    print("\nInstall it with these commands:")
    print("  pip install playwright")
    print("  playwright install chromium")
    exit(1)

# Configuration
SCREENSHOT_WIDTH = 3840  # 4K width
SCREENSHOT_HEIGHT = 2160  # 4K height
OUTPUT_FOLDER = "screenshots"

# Pages to screenshot
PAGES = [
    ("index.html", "01-homepage"),
    ("service-area-dublin.html", "02-service-area-dublin"),
    ("ac-repair.html", "03-ac-repair-service"),
    ("maintenance-plans.html", "04-maintenance-plans"),
    ("financing.html", "05-financing"),
    ("technician-bio.html", "06-technician-bio"),
    ("reviews.html", "07-customer-reviews"),
    ("emergency-service.html", "08-emergency-service")
]

async def take_screenshots():
    """Generate all screenshots"""
    
    print("=" * 70)
    print("Precision Climate Solutions - Screenshot Generator (Playwright)")
    print("=" * 70)
    print(f"Resolution: {SCREENSHOT_WIDTH}x{SCREENSHOT_HEIGHT} (4K)")
    print(f"Output folder: {OUTPUT_FOLDER}/")
    print("=" * 70)
    print()
    
    # Create output folder
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    
    async with async_playwright() as p:
        # Launch browser
        print("Starting Chromium browser...")
        browser = await p.chromium.launch(headless=False)
        
        # Create context with 4K viewport
        context = await browser.new_context(
            viewport={'width': SCREENSHOT_WIDTH, 'height': SCREENSHOT_HEIGHT},
            device_scale_factor=1
        )
        
        page = await context.new_page()
        
        try:
            for i, (file_name, output_name) in enumerate(PAGES, 1):
                if not os.path.exists(file_name):
                    print(f"[{i}/{len(PAGES)}] ⚠ SKIPPED: {file_name} (file not found)")
                    continue
                
                print(f"\n[{i}/{len(PAGES)}] Processing {file_name}...")
                
                # Get absolute file path
                abs_path = Path(file_name).absolute().as_uri()
                
                # Navigate to page
                await page.goto(abs_path)
                
                # Wait for page to load
                await page.wait_for_load_state('networkidle')
                await asyncio.sleep(1)
                
                # Take viewport screenshot (above the fold)
                output_path = os.path.join(OUTPUT_FOLDER, f"{output_name}.png")
                await page.screenshot(path=output_path, full_page=False)
                print(f"  ✓ Above-the-fold: {output_name}.png")
                
                # Take full page screenshot
                output_path_full = os.path.join(OUTPUT_FOLDER, f"{output_name}-full-page.png")
                await page.screenshot(path=output_path_full, full_page=True)
                print(f"  ✓ Full page: {output_name}-full-page.png")
            
            print("\n" + "=" * 70)
            print("✓ All screenshots generated successfully!")
            print("=" * 70)
            print(f"\nScreenshots saved in: {os.path.abspath(OUTPUT_FOLDER)}/")
            print(f"Total files: {len(PAGES) * 2} images ({len(PAGES)} pages × 2 versions)")
            print("\nEach page has two versions:")
            print("  1. Standard: Above-the-fold view (4K viewport)")
            print("  2. Full-page: Complete page scroll")
            
        except Exception as e:
            print(f"\n✗ Error: {e}")
        
        finally:
            await browser.close()
            print("\nBrowser closed.")

def main():
    """Main entry point"""
    asyncio.run(take_screenshots())

if __name__ == "__main__":
    main()
