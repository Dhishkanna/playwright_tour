# import re
# from playwright.sync_api import Page, expect
#
# def test_example(page: Page) -> None:
#     # Step 1: Navigate to your site
#     page.goto("https://temple-tourism-test-frontend.vercel.app/", wait_until="domcontentloaded")
#
#     # Step 2: Wait for navigation to load and ensure "Home" link exists
#     page.wait_for_selector("nav >> text=Home", timeout=10000)
#     page.get_by_role("navigation").get_by_role("link", name="Home").click()
#
#     # Step 3: Booking steps
#     page.get_by_role("button", name="🚐 Book Now").click()
#     page.get_by_role("button", name="Choose date").click()
#     page.get_by_role("button", name="Next month").click()
#     page.get_by_role("button", name="Next month").click()
#
#     # ✅ Fix strict mode violation by choosing the first calendar cell
#     page.get_by_role("gridcell", name="30").first.click()
#
#     page.get_by_role("button", name="Book Now").click()
#     page.get_by_role("button", name="View Seats").click()
#
#     # Step 4: Select seats safely
#     page.wait_for_selector("label", timeout=5000)
#     page.locator("label").filter(has_text=re.compile(r"^3$")).click()
#     page.get_by_role("checkbox", name="4", exact=True).check()
#     page.locator("label").filter(has_text=re.compile(r"^7$")).click()
#
#     # Step 5: Fill user details
#     page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
#     page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
#     page.locator("select[name='proof']").select_option("aadhar")
#     page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("7896541236998")
#     page.get_by_role("textbox", name="Enter Your Name *").first.fill("Dhinesh Test one")
#     page.get_by_role("textbox", name="Enter Your Age").first.fill("12")
#     page.get_by_role("combobox").nth(1).select_option("male")
#
#     # Continue with the rest of your test

#
# import re
# from playwright.sync_api import Page, expect
#
# def test_example(page: Page) -> None:
#     # Step 1: Navigate to your site
#     page.goto("https://temple-tourism-test-frontend.vercel.app/", wait_until="domcontentloaded")
#
#     # Step 2: Wait for navigation to load and ensure "Home" link exists
#     page.wait_for_selector("nav >> text=Home", timeout=10000)
#     page.get_by_role("navigation").get_by_role("link", name="Home").click()
#
#     # Step 3: Booking steps
#     page.get_by_role("button", name="🚐 Book Now").click()
#     page.get_by_role("button", name="Choose date").click()
#     page.get_by_role("button", name="Next month").click()
#     page.get_by_role("button", name="Next month").click()
#
#     # ✅ Fix strict mode violation by choosing the first matching calendar cell
#     calendar_day = page.get_by_role("gridcell", name="30").first
#     calendar_day.wait_for(state="visible", timeout=5000)
#     calendar_day.click()
#
#     page.get_by_role("button", name="Book Now").click()
#     page.get_by_role("button", name="View Seats").click()
#
#     # Step 4: Select seats safely
#     page.wait_for_selector("label", timeout=5000)
#     page.locator("label").filter(has_text=re.compile(r"^3$")).first.click()
#
#     # Wait for checkbox to be visible and click the first match
#     seat_checkbox = page.get_by_role("checkbox", name="4", exact=True).first
#     seat_checkbox.wait_for(state="visible", timeout=5000)
#     seat_checkbox.check()
#
#     page.locator("label").filter(has_text=re.compile(r"^7$")).first.click()
#
#     # Step 5: Fill user details
#     page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
#     page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
#     page.locator("select[name='proof']").select_option("aadhar")
#     page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("7896541236998")
#     page.get_by_role("textbox", name="Enter Your Name *").first.fill("Dhinesh Test one")
#     page.get_by_role("textbox", name="Enter Your Age").first.fill("12")
#     page.get_by_role("combobox").nth(1).select_option("male")
#
#     # Step 6: Continue with rest of your test

#
# import re
# from playwright.sync_api import Page, expect
#
# def test_example(page: Page) -> None:
#     # Step 1: Navigate to your site
#     page.goto("https://temple-tourism-test-frontend.vercel.app/", wait_until="domcontentloaded")
#
#     # Step 2: Wait for navigation to load and ensure "Home" link exists
#     page.wait_for_selector("nav >> text=Home", timeout=10000)
#     page.get_by_role("navigation").get_by_role("link", name="Home").click()
#
#     # Step 3: Booking steps
#     page.get_by_role("button", name="🚐 Book Now").click()
#     page.get_by_role("button", name="Choose date").click()
#     page.get_by_role("button", name="Next month").click()
#     page.get_by_role("button", name="Next month").click()
#
#     # ✅ Fix strict mode violation by choosing the first matching calendar cell
#     page.get_by_role("gridcell", name="30").first.wait_for(state="visible", timeout=5000)
#     page.get_by_role("gridcell", name="30").first.click()
#
#     page.get_by_role("button", name="Book Now").click()
#     page.get_by_role("button", name="View Seats").click()
#
#     # Step 4: Select seats safely
#     page.wait_for_selector("label", timeout=5000)
#     page.locator("label").filter(has_text=re.compile(r"^3$")).first.click()
#
#     # ✅ Wait for the checkbox to appear before interacting
#     checkbox_locator = page.get_by_role("checkbox", name="4", exact=True).first
#     checkbox_locator.wait_for(state="attached", timeout=5000)  # wait until it exists in DOM
#     checkbox_locator.wait_for(state="visible", timeout=5000)   # wait until it's visible
#     checkbox_locator.check()
#
#     page.locator("label").filter(has_text=re.compile(r"^7$")).first.click()
#
#     # Step 5: Fill user details
#     page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
#     page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
#     page.locator("select[name='proof']").select_option("aadhar")
#     page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("7896541236998")
#     page.get_by_role("textbox", name="Enter Your Name *").first.fill("Dhinesh Test one")
#     page.get_by_role("textbox", name="Enter Your Age").first.fill("12")
#     page.get_by_role("combobox").nth(1).select_option("male")


#
#
# import re
# from playwright.sync_api import Page, expect
#
# def test_example(page: Page) -> None:
#     # Step 1: Navigate to your site
#     page.goto("https://temple-tourism-test-frontend.vercel.app/", wait_until="domcontentloaded")
#
#     # Step 2: Wait for navigation to load and ensure "Home" link exists
#     page.wait_for_selector("nav >> text=Home", timeout=10000)
#     page.get_by_role("navigation").get_by_role("link", name="Home").click()
#
#     # Step 3: Booking steps
#     page.get_by_role("button", name="🚐 Book Now").click()
#     page.get_by_role("button", name="Choose date").click()
#     page.get_by_role("button", name="Next month").click()
#     page.get_by_role("button", name="Next month").click()
#
#     # ✅ Fix strict mode violation by choosing the first matching calendar cell
#     page.get_by_role("gridcell", name="30").first.wait_for(state="visible", timeout=5000)
#     page.get_by_role("gridcell", name="30").first.click()
#
#     page.get_by_role("button", name="Book Now").click()
#     page.get_by_role("button", name="View Seats").click()
#
#     # ✅ Wait for seat layout to load
#     page.wait_for_selector("label", timeout=10000)
#
#     # Step 4: Select seats safely
#     page.locator("label").filter(has_text=re.compile(r"^3$")).first.click()
#
#     # ✅ Dynamic handling of seat '4' – not assuming it's a checkbox
#     seat_4 = page.locator("label, button, div").filter(has_text=re.compile(r"^4$")).first
#     seat_4.wait_for(state="visible", timeout=10000)
#     seat_4.click()
#
#     page.locator("label").filter(has_text=re.compile(r"^7$")).first.click()
#
#     # Step 5: Fill user details
#     page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124302587")
#     page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
#     page.locator("select[name='proof']").select_option("aadhar")
#     page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("7896541236998")
#     page.get_by_role("textbox", name="Enter Your Name *").first.fill("Dhinesh Test one")
#     page.get_by_role("textbox", name="Enter Your Age").first.fill("12")
#     page.get_by_role("combobox").nth(1).select_option("male")

import re
from playwright.sync_api import Page, expect

def test_example(page: Page) -> None:
    # Step 1: Navigate to your site
    page.goto("https://temple-tourism-test-frontend.vercel.app/", wait_until="domcontentloaded")

    # Step 2: Wait for navigation and click Home
    page.wait_for_selector("nav >> text=Home", timeout=10000)
    page.get_by_role("navigation").get_by_role("link", name="Home").click()

    # Step 3: Booking flow
    page.get_by_role("button", name="🚐 Book Now").click()
    page.get_by_role("button", name="Choose date").click()
    page.get_by_role("button", name="Next month").click()
    page.get_by_role("button", name="Next month").click()

    page.get_by_role("gridcell", name="30").first.wait_for(state="visible")
    page.get_by_role("gridcell", name="30").first.click()

    page.get_by_role("button", name="Book Now").click()
    page.get_by_role("button", name="View Seats").click()

    # Step 4: Select seats
    page.wait_for_selector("label", timeout=10000)
    page.locator("label").filter(has_text=re.compile(r"^3$")).first.click()
    page.locator("label, button, div").filter(has_text=re.compile(r"^4$")).first.click()
    page.locator("label").filter(has_text=re.compile(r"^7$")).first.click()

    # ✅ Step 5: Wait for passenger-detail form
    # Some UIs load this after seats are picked
    page.wait_for_timeout(2000)  # small buffer for UI transition
    page.wait_for_selector("form, input, text=Enter Your Name", timeout=15000)

    # Use flexible locator (role or placeholder or label)
    name_box = (
        page.get_by_role("textbox", name=re.compile(r"Enter Your Name", re.I)).first
        if page.get_by_role("textbox", name=re.compile(r"Enter Your Name", re.I)).count() > 0
        else page.locator("input[placeholder*='Name'], input[name*='name']").first
    )

    name_box.scroll_into_view_if_needed()
    name_box.fill("Dhinesh Test one")

    # Fill the rest
    page.get_by_role("textbox", name=re.compile("Mobile Number", re.I)).fill("8124302587")
    page.get_by_role("textbox", name=re.compile("Email", re.I)).fill("dhineshkumar3797@gmail.com")
    page.locator("select[name='proof']").select_option("aadhar")
    page.locator("input[name*='id']").fill("7896541236998")
    page.locator("input[name*='age']").fill("12")
    page.get_by_role("combobox").nth(1).select_option("male")


