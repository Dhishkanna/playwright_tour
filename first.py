from playwright.sync_api import sync_playwright

def run_login_test():
    with sync_playwright() as p:
        # Launch the browser
        browser = p.chromium.launch(headless=False)  # Set True to hide browser
        page = browser.new_page()

        # Navigate to the website
        page.goto("https://example.com/login")  # 🔹 Change to your site URL

        # Enter username and password
        page.fill('input[name="username"]', "your_username")
        page.fill('input[name="password"]', "your_password")

        # Click login button
        page.click('button[type="submit"]')

        # Wait for navigation or success message
        page.wait_for_load_state("networkidle")

        # Optionally verify login success
        if "dashboard" in page.url:
            print(" Login successful!")
        else:
            print(" Login failed or redirected elsewhere.")

        # Take a screenshot
        page.screenshot(path="login_result.png")

        # Close browser
        browser.close()


if __name__ == "__main__":
    run_login_test()
