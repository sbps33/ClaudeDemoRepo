# Playwright Browser Control Guide

## ✅ Installation Complete!

Playwright is successfully installed and working in your environment!

- **Python Package**: Playwright 1.55.0
- **Browsers**: Chromium 140.0.7339.16, Firefox 141.0
- **Status**: Ready to use!

## Quick Start Examples

### 1. Basic Browser Launch (`simple_browser.py`)

```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()
    page.goto('data:text/html,<h1>Hello World!</h1>')
    print(page.title())
    browser.close()
```

### 2. What You Can Do with Playwright

#### Navigate and Interact
```python
# Navigate to a URL (if internet is available)
page.goto('https://example.com')

# Click elements
page.click('#button-id')
page.click('text=Click me')

# Fill forms
page.fill('#username', 'myuser')
page.fill('#password', 'mypass')
page.press('#password', 'Enter')

# Select dropdown options
page.select_option('#dropdown', 'option-value')

# Check/uncheck checkboxes
page.check('#agree-terms')
page.uncheck('#newsletter')
```

#### Extract Data
```python
# Get text content
text = page.inner_text('h1')
all_links = page.locator('a').all_inner_texts()

# Get attributes
href = page.get_attribute('a', 'href')

# Evaluate JavaScript
result = page.evaluate('() => document.title')
```

#### Screenshots and PDFs
```python
# Take screenshot
page.screenshot(path='screenshot.png')
page.screenshot(path='fullpage.png', full_page=True)

# Generate PDF
page.pdf(path='page.pdf')
```

#### Wait for Elements
```python
# Wait for element to appear
page.wait_for_selector('#dynamic-content')

# Wait for navigation
page.wait_for_load_state('networkidle')

# Wait for timeout
page.wait_for_timeout(1000)  # 1 second
```

### 3. Working Example: Form Automation

```python
from playwright.sync_api import sync_playwright

def automate_form():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()

        # Load form HTML
        html = '''
        <html>
        <body>
            <form id="myForm">
                <input id="name" type="text">
                <input id="email" type="email">
                <button type="submit">Submit</button>
            </form>
        </body>
        </html>
        '''
        page.goto(f'data:text/html,{html}')

        # Fill the form
        page.fill('#name', 'John Doe')
        page.fill('#email', 'john@example.com')

        # Get values
        name = page.input_value('#name')
        email = page.input_value('#email')

        print(f"Name: {name}, Email: {email}")

        browser.close()
```

### 4. Browser Options

```python
# Launch with custom arguments
browser = p.chromium.launch(
    headless=True,  # Run without GUI
    args=[
        '--no-sandbox',
        '--disable-dev-shm-usage',
        '--disable-gpu'
    ]
)

# Use Firefox instead
browser = p.firefox.launch(headless=True)

# Use WebKit (Safari)
browser = p.webkit.launch(headless=True)

# Non-headless mode (with GUI - if display available)
browser = p.chromium.launch(headless=False)
```

### 5. Advanced Features

#### Multiple Pages/Tabs
```python
context = browser.new_context()
page1 = context.new_page()
page2 = context.new_page()

page1.goto('https://example.com')
page2.goto('https://example.org')
```

#### Mobile Emulation
```python
iphone = p.devices['iPhone 12']
context = browser.new_context(**iphone)
page = context.new_page()
```

#### Custom Viewport
```python
page = browser.new_page(viewport={'width': 1920, 'height': 1080})
```

#### Handle Dialogs
```python
page.on('dialog', lambda dialog: dialog.accept())
```

## Common Use Cases

### Web Scraping
```python
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto('https://example.com')

    # Extract all links
    links = page.eval_on_selector_all(
        'a',
        '(elements) => elements.map(e => e.href)'
    )

    browser.close()
```

### Automated Testing
```python
def test_login():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()

        page.goto('https://myapp.com/login')
        page.fill('#username', 'testuser')
        page.fill('#password', 'testpass')
        page.click('button[type=submit]')

        # Assert successful login
        assert page.url == 'https://myapp.com/dashboard'

        browser.close()
```

### Taking Screenshots
```python
from playwright.sync_api import sync_playwright

def capture_screenshot(url, output_path):
    with sync_playwright() as p:
        browser = p.chromium.launch()
        page = browser.new_page()
        page.goto(url)
        page.screenshot(path=output_path, full_page=True)
        browser.close()
        print(f"Screenshot saved to {output_path}")
```

## Environment Notes

- ✅ Headless mode works perfectly
- ✅ All browser automation features available
- ⚠️ Some system dependencies are missing for GUI mode
- ✅ Best to use `headless=True` in this environment
- ✅ Use `data:` URLs or local HTML for offline testing

## Resources

- [Playwright Python Docs](https://playwright.dev/python/)
- [API Reference](https://playwright.dev/python/docs/api/class-playwright)
- [Examples](https://playwright.dev/python/docs/intro)

## Next Steps

1. Run `simple_browser.py` to verify installation
2. Modify the examples for your specific needs
3. Check out the official Playwright documentation for more advanced features

Happy automating! 🚀
