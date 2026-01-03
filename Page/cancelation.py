import re
from playwright.sync_api import Page, expect
from playwright.sync_api import sync_playwright


def test_exampletwo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100)
        page = browser.new_page()
        page.goto("https://temple-tourism-test-frontend.vercel.app/")
        page.get_by_role("button", name="🚐 Book Now").click()
        page.locator("span").filter(has_text="YYYY").first.click()
        page.get_by_text("DD/MM/YYYY").click()
        page.get_by_role("spinbutton", name="Day").fill("01")
        page.get_by_role("spinbutton", name="Month").fill("2")
        page.get_by_role("spinbutton", name="Year").fill("2027")
        page.get_by_role("button", name="Cancel Ticket").click()
        page.get_by_role("textbox", name="Enter phone number").click()
        page.get_by_role("textbox", name="Enter phone number").fill("8124601242")
        page.get_by_role("textbox", name="Enter PNR number").click()
        page.get_by_role("textbox", name="Enter PNR number").click()
        page.get_by_role("textbox", name="Enter PNR number").fill("T472087188")
        # page.wait_for_selector('input[placeholder="Enter PNR number"]', timeout=15000)
        print("Clicking Cancel button...")
        page.get_by_role("button", name="Cancel Ticket").click()
        print("Clicking Cancel button...")
        page.wait_for_timeout(10000)
        page.get_by_role("button", name="Cancel Ticket").click()
        # Wait for OTP popup to appear
        # page.wait_for_selector('text="Enter your OTP here"', timeout=30000)
        page.get_by_role("textbox", name="Enter your OTP").fill("1184")

        print("Please enter your OTP manually...")
        page.wait_for_timeout(20000)
        page.get_by_role("button", name="Agree").click()
        print("OTP submitted successfully!")
        page.wait_for_timeout(20000)
        browser.close()



if __name__ == "__main__":
    test_exampletwo()
