"""
Screenshot Generator for Precision Climate Solutions Website
Generates 4K (3840x2160) desktop screenshots with browser chrome visible
"""

import os
import time
from pathlib import Path

try:
    from selenium import webdriver
    from selenium.webdriver.chrome.service import Service
    from selenium.webdriver.chrome.options import Options
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
except ImportError:
    print("ERROR: Selenium not installed.")
    print("Install it with: pip install selenium")
    print("\nYou'll also need Chrome/Chromium browser installed.")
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

def setup_driver():
    """Setup Chrome driver with appropriate options"""
    chrome_options = Options()
    
    # Set window size to 4K
    chrome_options.add_argument(f"--window-size={SCREENSHOT_WIDTH},{SCREENSHOT_HEIGHT}")
    
    # Additional options for better screenshots
    chrome_options.add_argument("--force-device-scale-factor=1")
    chrome_options.add_argument("--high-dpi-support=1")
    chrome_options.add_argument("--disable-gpu")
    chrome_options.add_argument("--disable-dev-shm-usage")
    chrome_options.add_argument("--no-sandbox")
    
    # Disable automation flags for more realistic appearance
    chrome_options.add_experimental_option("excludeSwitches", ["enable-automation"])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    try:
        driver = webdriver.Chrome(options=chrome_options)
        return driver
    except Exception as e:
        print(f"Error setting up Chrome driver: {e}")
        print("\nMake sure you have Chrome browser installed.")
        print("Selenium will try to download ChromeDriver automatically.")
        raise

def take_screenshot(driver, file_path, output_name):
    """Take a screenshot of the given page"""
    
    # Convert to absolute path
    abs_path = Path(file_path).absolute().as_uri()
    
    print(f"Loading: {file_path}")
    driver.get(abs_path)
    
    # Wait for page to load
    time.sleep(2)
    
    # Scroll to top to ensure we capture from the top
    driver.execute_script("window.scrollTo(0, 0);")
    time.sleep(0.5)
    
    # Create output folder if it doesn't exist
    os.makedirs(OUTPUT_FOLDER, exist_ok=True)
    
    # Take screenshot
    output_path = os.path.join(OUTPUT_FOLDER, f"{output_name}.png")
    driver.save_screenshot(output_path)
    
    print(f"✓ Saved: {output_path}")
    
    # Also take a full page screenshot if page is longer
    total_height = driver.execute_script("return document.body.scrollHeight")
    if total_height > SCREENSHOT_HEIGHT:
        output_path_full = os.path.join(OUTPUT_FOLDER, f"{output_name}-full-page.png")
        
        # Set window size to capture full page
        driver.set_window_size(SCREENSHOT_WIDTH, total_height)
        time.sleep(0.5)
        
        driver.save_screenshot(output_path_full)
        print(f"✓ Saved full page: {output_path_full}")
        
        # Reset window size
        driver.set_window_size(SCREENSHOT_WIDTH, SCREENSHOT_HEIGHT)

def main():
    """Main function to generate all screenshots"""
    
    print("=" * 60)
    print("Precision Climate Solutions - Screenshot Generator")
    print("=" * 60)
    print(f"Resolution: {SCREENSHOT_WIDTH}x{SCREENSHOT_HEIGHT} (4K)")
    print(f"Output folder: {OUTPUT_FOLDER}/")
    print("=" * 60)
    print()
    
    # Check if HTML files exist
    missing_files = []
    for file_name, _ in PAGES:
        if not os.path.exists(file_name):
            missing_files.append(file_name)
    
    if missing_files:
        print("ERROR: The following HTML files are missing:")
        for file in missing_files:
            print(f"  - {file}")
        print("\nMake sure you're running this script from the website directory.")
        return
    
    # Setup driver
    print("Starting Chrome browser...")
    try:
        driver = setup_driver()
    except Exception as e:
        print(f"\nFailed to start browser: {e}")
        return
    
    try:
        # Generate screenshots for each page
        for i, (file_name, output_name) in enumerate(PAGES, 1):
            print(f"\n[{i}/{len(PAGES)}] Processing {file_name}...")
            take_screenshot(driver, file_name, output_name)
        
        print("\n" + "=" * 60)
        print("✓ All screenshots generated successfully!")
        print("=" * 60)
        print(f"\nScreenshots saved in: {os.path.abspath(OUTPUT_FOLDER)}/")
        print(f"Total files: {len(PAGES)} pages (+ full-page versions)")
        
    except Exception as e:
        print(f"\nError during screenshot generation: {e}")
    
    finally:
        # Close browser
        driver.quit()
        print("\nBrowser closed.")

if __name__ == "__main__":
    main()
