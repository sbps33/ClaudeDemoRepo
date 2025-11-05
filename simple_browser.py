#!/usr/bin/env python3
"""
Simple Playwright example - Basic browser control
"""

from playwright.sync_api import sync_playwright
import sys

def main():
    print("Launching browser...")

    try:
        with sync_playwright() as p:
            # Launch browser
            browser = p.chromium.launch(
                headless=True,
                args=['--no-sandbox', '--disable-dev-shm-usage']
            )

            print("✓ Browser launched successfully!")
            print(f"✓ Browser version: {browser.version}")

            # Create a context and page
            context = browser.new_context()
            page = context.new_page()

            print("✓ Page created!")

            # Simple HTML content
            page.goto('data:text/html,<h1>Hello from Playwright!</h1><p>Browser is working!</p>')

            print("✓ Content loaded!")
            print(f"✓ Page URL: {page.url[:50]}...")

            # Close browser
            browser.close()
            print("✓ Browser closed successfully!")
            print("\n✅ Playwright is working!")

    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()
