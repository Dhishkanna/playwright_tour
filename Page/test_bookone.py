import pytest
from playwright.sync_api import Page

@pytest.mark.parametrize("run_id", range(1, 301))  # runs 300 times
def test_booking(page: Page, run_id):
    print(f"\n🔁 Running iteration {run_id}/300")

    try:
        # page.goto("https://www.templetourism.co.in/booking")
        page.goto("https://temple-tourism-test-frontend.vercel.app/")

        page.get_by_role("button", name="Book Now").click()
        page.get_by_role("button", name="Choose date").click()
        page.get_by_role("button", name="Next month").click()
        page.get_by_role("button", name="Next month").click()
        page.get_by_role("button", name="Next month").click()
        page.get_by_role("button", name="Previous month").click()

        # safer fix for multiple same dates
        page.get_by_role("gridcell", name="30").first.click()

        page.get_by_role("button", name="Book Now").click()
        page.get_by_role("button", name="View Seats").click()
        page.get_by_role("checkbox", name="15").check()
        page.get_by_role("checkbox", name="16").check()
        page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
        page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
        page.locator("select[name='proof']").select_option("aadhar")
        page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("78945621234659")
        page.get_by_role("textbox", name="Enter Your Name *").first.fill("Dhineshkumar")
        page.get_by_role("textbox", name="Enter Your Name *").nth(1).fill("Kumar")
        page.get_by_role("textbox", name="Enter Your Age").first.fill("25")
        page.get_by_role("textbox", name="Enter Your Age").nth(1).fill("23")
        page.get_by_role("combobox").nth(1).select_option("female")
        page.get_by_role("combobox").nth(3).select_option("male")
        page.locator(".terms-container > input").check()
        page.get_by_role("button", name="Confirm Booking").click()

        # back to homepage
        page.goto("https://temple-tourism-test-frontend.vercel.app/")

    except Exception as e:
        pytest.fail(f"❌ Failed on iteration {run_id}: {e}")
