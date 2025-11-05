#!/usr/bin/env python3
"""
Simple Playwright browser automation example.
This script demonstrates basic browser control capabilities.
"""

from playwright.sync_api import sync_playwright
import time

def main():
    print("Starting Playwright browser automation...")

    with sync_playwright() as p:
        # Launch browser in headless mode (no GUI)
        # You can use chromium, firefox, or webkit
        browser = p.chromium.launch(headless=True)

        # Create a new page
        page = browser.new_page()

        # Navigate to a website
        print("Navigating to example.com...")
        page.goto('https://example.com')

        # Get the page title
        title = page.title()
        print(f"Page title: {title}")

        # Get the page content
        content = page.content()
        print(f"Page content length: {len(content)} characters")

        # Take a screenshot
        screenshot_path = '/home/user/ClaudeDemoRepo/screenshot.png'
        page.screenshot(path=screenshot_path)
        print(f"Screenshot saved to: {screenshot_path}")

        # Find and print text from h1 element
        h1_text = page.locator('h1').first.inner_text()
        print(f"H1 text: {h1_text}")

        # Close browser
        browser.close()
        print("Browser automation completed!")

if __name__ == '__main__':
    main()
