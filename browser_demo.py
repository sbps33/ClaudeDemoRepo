#!/usr/bin/env python3
"""
Playwright browser automation demo - works without internet.
This demonstrates browser control capabilities using local HTML.
"""

from playwright.sync_api import sync_playwright

def main():
    print("🌐 Starting Playwright browser automation demo...\n")

    with sync_playwright() as p:
        # Launch browser in headless mode
        print("✓ Launching Chromium browser...")
        browser = p.chromium.launch(headless=True)

        # Create a new page
        page = browser.new_page()
        print("✓ Browser page created\n")

        # Create and navigate to local HTML content
        html_content = """
        <!DOCTYPE html>
        <html>
        <head>
            <title>Playwright Demo Page</title>
            <style>
                body { font-family: Arial, sans-serif; padding: 20px; }
                h1 { color: #0066cc; }
                button { padding: 10px 20px; font-size: 16px; cursor: pointer; }
                #result { margin-top: 20px; padding: 10px; background: #f0f0f0; }
            </style>
        </head>
        <body>
            <h1>Welcome to Playwright Browser Control!</h1>
            <p>This page is being controlled by Python + Playwright</p>
            <button id="myButton">Click Me!</button>
            <div id="result"></div>
            <script>
                document.getElementById('myButton').addEventListener('click', function() {
                    document.getElementById('result').innerHTML = 'Button was clicked!';
                });
            </script>
        </body>
        </html>
        """

        print("📄 Loading local HTML content...")
        page.set_content(html_content)

        # Get and display page title
        title = page.title()
        print(f"✓ Page title: '{title}'")

        # Find and display the h1 text
        h1_text = page.locator('h1').inner_text()
        print(f"✓ H1 text: '{h1_text}'")

        # Find and display the paragraph text
        p_text = page.locator('p').inner_text()
        print(f"✓ Paragraph: '{p_text}'")

        # Click the button
        print("\n🖱️  Clicking the button...")
        page.click('#myButton')

        # Check the result after clicking
        result_text = page.locator('#result').inner_text()
        print(f"✓ Result after click: '{result_text}'")

        # Take a screenshot
        screenshot_path = '/home/user/ClaudeDemoRepo/demo_screenshot.png'
        page.screenshot(path=screenshot_path)
        print(f"\n📸 Screenshot saved to: {screenshot_path}")

        # Demonstrate form filling
        print("\n📝 Demonstrating more capabilities...")
        page.set_content("""
        <html>
        <body>
            <input id="name" type="text" placeholder="Enter name">
            <input id="email" type="email" placeholder="Enter email">
            <textarea id="message" placeholder="Enter message"></textarea>
        </body>
        </html>
        """)

        page.fill('#name', 'John Doe')
        page.fill('#email', 'john@example.com')
        page.fill('#message', 'This is automated by Playwright!')

        name_value = page.input_value('#name')
        email_value = page.input_value('#email')
        message_value = page.input_value('#message')

        print(f"✓ Filled form fields:")
        print(f"  - Name: {name_value}")
        print(f"  - Email: {email_value}")
        print(f"  - Message: {message_value}")

        # Close browser
        browser.close()
        print("\n✅ Browser automation demo completed successfully!")
        print("\n💡 You now have full browser control capabilities!")
        print("   You can: navigate pages, click elements, fill forms,")
        print("   take screenshots, execute JavaScript, and much more!")

if __name__ == '__main__':
    main()
