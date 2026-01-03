import re
from playwright.sync_api import Page, expect

# ✅ Use lowercase 'page' fixture name (not 'Page')
def test_example(page: Page) -> None:
    page.goto("https://www.templetourism.co.in/")

    expect(page.get_by_role("button", name="🚐 Book Now")).to_be_visible()
    page.get_by_role("button", name="🚐 Book Now").click()
    page.get_by_role("button", name="Choose date").click()
    page.get_by_role("button", name="Next month").click()
    page.get_by_role("button", name="Next month").click()
    page.get_by_role("gridcell", name="30").click()
    page.get_by_role("button", name="Book Now").click()
    page.get_by_role("button", name="View Seats").click()

    page.get_by_role("checkbox", name="1", exact=True).check()
    page.get_by_role("checkbox", name="2", exact=True).check()
    page.get_by_role("checkbox", name="6", exact=True).check()
    page.get_by_role("checkbox", name="5", exact=True).check()

    page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
    page.get_by_role("textbox", name="Enter Your Email").fill("kjbjbblj@gmail.com")

    page.locator("select[name='proof']").select_option("aadhar")
    page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("879879546546631")

    page.get_by_role("textbox", name="Enter Your Name *").nth(0).fill("DHinesh")
    page.get_by_role("textbox", name="Enter Your Name *").nth(1).fill("dhinesh one")
    page.get_by_role("textbox", name="Enter Your Name *").nth(2).fill("dhinesh two")
    page.get_by_role("textbox", name="Enter Your Name *").nth(3).fill("dhinsh threee")

    page.get_by_role("textbox", name="Enter Your Age").nth(0).fill("26")
    page.get_by_role("textbox", name="Enter Your Age").nth(1).fill("32")
    page.get_by_role("textbox", name="Enter Your Age").nth(2).fill("25")
    page.get_by_role("textbox", name="Enter Your Age").nth(3).fill("52")

    page.locator("select[name='gender']").nth(3).select_option("male")
    page.get_by_role("combobox").nth(5).select_option("female")
    page.get_by_role("combobox").nth(3).select_option("male")
    page.get_by_role("combobox").nth(1).select_option("transgender")

    page.locator(".terms-container > input").check()
    page.get_by_role("button", name="Confirm Booking").click()

    # ⚠️ Accessing iframe needs a small fix
    frame = page.frame_locator("iframe")
    frame.get_by_test_id("checkout-close").click()
    frame.get_by_test_id("confirm-positive").click()
