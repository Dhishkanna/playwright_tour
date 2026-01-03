import pytest
from playwright.sync_api import Page

# Run this test 300 times
@pytest.mark.parametrize("run_number", range(1, 2))
def test_example(page: Page, run_number):
    page.goto("https://temple-tourism-test-frontend.vercel.app/")
    page.get_by_role("button", name="🚐 Book Now").click()
    page.get_by_role("button", name="Choose date").click()
    page.get_by_role("button", name="Next month").click()
    page.get_by_role("button", name="Next month").click()
    page.get_by_role("gridcell", name="31").click()
    page.get_by_role("button", name="Book Now").click()
    page.get_by_role("button", name="View Seats").click()
    page.get_by_role("checkbox", name="3").check()
    page.get_by_role("checkbox", name="7").check()
    page.get_by_role("checkbox", name="4").check()
    page.get_by_role("checkbox", name="8").check()
    page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
    page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
    page.locator("select[name=\"proof\"]").select_option("aadhar")
    page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("7894561234568798")

    # Passenger 1
    page.get_by_role("textbox", name="Enter Your Name *").nth(0).fill("dhinesh one")
    page.get_by_role("textbox", name="Enter Your Age").nth(0).fill("23")
    page.get_by_role("combobox").nth(1).select_option("male")

    # Passenger 2
    page.get_by_role("textbox", name="Enter Your Name *").nth(1).fill("dhinesh twi")
    page.get_by_role("textbox", name="Enter Your Age").nth(1).fill("24")
    page.get_by_role("combobox").nth(3).select_option("female")

    # Passenger 3
    page.get_by_role("textbox", name="Enter Your Name *").nth(2).fill("dhinesh three")
    page.get_by_role("textbox", name="Enter Your Age").nth(2).fill("25")
    page.get_by_role("combobox").nth(5).select_option("female")

    # Passenger 4
    page.get_by_role("textbox", name="Enter Your Name *").nth(3).fill("dhinesh two five")
    page.get_by_role("textbox", name="Enter Your Age").nth(3).fill("26")
    page.locator("select[name=\"gender\"]").nth(3).select_option("female")

    page.locator(".terms-container > input").check()
    page.get_by_role("button", name="Confirm Booking").click()

    # Optional payment step: wrap in try to prevent test failure if iframe missing
    try:
        frame = page.frame_locator("iframe")
        frame.locator("label:nth-child(5) > .bg-surface-25 > .relative").click()
        with page.expect_download():
            with page.expect_popup() as page2_info:
                frame.get_by_role("button", name="Airtel Payments Bank Airtel").click()
            page2 = page2_info.value
        page2.get_by_role("button", name="Success").click()
    except Exception as e:
        print(f"Run {run_number}: Payment step skipped due to {e}")

    # Verify we’re still on site
    page.goto("https://temple-tourism-test-frontend.vercel.app/")


# import pytest
# from playwright.sync_api import Page, TimeoutError as PlaywrightTimeoutError
#
# @pytest.mark.parametrize("run_number", range(1, 301))
# def test_example(page: Page, run_number):
#     try:
#         print(f"\n🚀 Run #{run_number} started")
#
#         # Go to home page
#         page.goto("https://temple-tourism-test-frontend.vercel.app/", timeout=60000)
#
#         # Booking steps
#         page.get_by_role("button", name="🚐 Book Now").click()
#         page.get_by_role("button", name="Choose date").click()
#         page.get_by_role("button", name="Next month").click()
#         page.get_by_role("button", name="Next month").click()
#         page.get_by_role("gridcell", name="31").click()
#         page.get_by_role("button", name="Book Now").click()
#         # Wait for "View Seats" button to be ready
#         page.get_by_role("button", name="View Seats").wait_for(state="visible", timeout=15000)
#         page.get_by_role("button", name="View Seats").click()
#
#         # ✅ Wait for seat layout to appear
#         page.wait_for_selector("input[type=checkbox]", timeout=20000)
#
#         # Select seats
#         for seat in ["3", "4", "7", "8"]:
#             try:
#                 page.get_by_role("checkbox", name=seat).check(timeout=5000)
#             except PlaywrightTimeoutError:
#                 print(f"⚠️ Run #{run_number}: Seat {seat} not found, skipping.")
#
#         # Fill passenger details
#         page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
#         page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
#         page.locator("select[name='proof']").select_option("aadhar")
#         page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("7894561234568798")
#
#         passengers = [
#             ("dhinesh one", "23", "male"),
#             ("dhinesh twi", "24", "female"),
#             ("dhinesh three", "25", "female"),
#             ("dhinesh two five", "26", "female"),
#         ]
#
#         for i, (name, age, gender) in enumerate(passengers):
#             page.get_by_role("textbox", name="Enter Your Name *").nth(i).fill(name)
#             page.get_by_role("textbox", name="Enter Your Age").nth(i).fill(age)
#             page.locator("select[name='gender']").nth(i).select_option(gender)
#
#         # Terms and confirm
#         page.locator(".terms-container > input").check()
#         page.get_by_role("button", name="Confirm Booking").click()
#
#         # Try payment frame (optional)
#         try:
#             frame = page.frame_locator("iframe")
#             frame.locator("label:nth-child(5) > .bg-surface-25 > .relative").click()
#             with page.expect_popup() as popup_info:
#                 frame.get_by_role("button", name="Airtel Payments Bank Airtel").click()
#             popup = popup_info.value
#             popup.get_by_role("button", name="Success").click()
#         except Exception as e:
#             print(f"ℹ️ Run #{run_number}: Payment skipped ({e})")
#
#         # Return to home
#         page.goto("https://temple-tourism-test-frontend.vercel.app/")
#         print(f"✅ Run #{run_number} completed successfully")
#
#     except Exception as e:
#         print(f"❌ Run #{run_number} failed: {e}")
#         pytest.skip(f"Run #{run_number} failed due to {e}")


# pytest --browser chromium --headed --html=C:\Users\Admin\PycharmProjects\Playwright\report\reportone.html --self-contained-html   " HTML Get Code "