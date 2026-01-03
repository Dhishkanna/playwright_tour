import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://temple-tourism-test-frontend.vercel.app/")
    page.get_by_role("navigation").get_by_role("link", name="Home").click()
    page.get_by_role("button", name="🚐 Book Now").click()
    # page.get_by_role("button", name="Choose date").click()
    # page.get_by_role("textbox", name="Choose date").fill("31/12/2025")
    page.get_by_text("DD/MM/YYYY").click()
    page.get_by_role("spinbutton", name="Day").click()
    page.get_by_role("spinbutton", name="Day").fill("31")
    page.get_by_role("spinbutton", name="Month").fill("12")
    page.get_by_role("spinbutton", name="Year").fill("2025")
    # page.get_by_role("button", name="Book Now").click()
    page.get_by_role("button", name="Book Now").click()
    page.get_by_role("button", name="View Seats").click()
    page.locator("label").filter(has_text="15").click()
    page.get_by_text("16").click()
    page.get_by_role("textbox", name="Enter Your Mobile Number *").click()
    page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124601242")
    page.get_by_role("textbox", name="Enter Your Email").click()
    page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
    page.get_by_text("ID Proof *Select ID Proof *").click()
    page.locator("select[name=\"proof\"]").select_option("aadhar")
    page.get_by_role("textbox", name="Enter Your ID Proof Number *").click()
    page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("789456123546")
    # page.wait_for_Timeout(3000)
    page.wait_for_timeout(3000)

    # Better: use placeholder or label instead of name
    page.wait_for_selector("input[placeholder='Enter Your Name *']")
    page.get_by_role("textbox", name="Enter Your Name *").click()
    page.get_by_role("textbox", name="Enter Your Name*").fill("test one")
    page.get_by_role("textbox", name="Enter Your Name").nth(1).click()
    page.get_by_role("textbox", name="Enter Your Name").nth(1).fill("test two")
    # page.get_by_role("textbox", name="Enter Your Age").nth(1).click()
    page.get_by_role("textbox", name="Enter Your Age").nth(1).fill("23")
    # page.get_by_role("textbox", name="Enter Your Age").first.click()
    page.get_by_role("textbox", name="Enter Your Age").first.fill("56")
    page.get_by_role("combobox").nth(1).select_option("male")
    page.get_by_role("combobox").nth(3).select_option("female")
    page.locator(".terms-container > input").check()
    page.get_by_role("button", name="Confirm Booking").click()
    # page.locator("iframe").content_frame.locator("label:nth-child(4) > .bg-surface-25 > .relative").click()
    # page.locator("iframe").content_frame.locator(".bg-surface-25.px-2.py-2.transition-all.duration-300.ease-in-out.empty\\:hidden.focus-visible\\:border-solid.focus-visible\\:border-opacity-100.peer-checked\\:bg-surface.extra-light-theme\\:bg-surface-600\\/10.rounded-tr-lg > .relative").click()
    # with page.expect_popup() as page1_info:
    #     page.locator("iframe").content_frame.get_by_role("button", name="Airtel Payments Bank Airtel").click()
    # page1 = page1_info.value
    # page1.get_by_role("button", name="Success").click()
    # with page.expect_download() as download_info:
    #     page.goto("https://temple-tourism-test-frontend.vercel.app/")
    # download = download_info.value
