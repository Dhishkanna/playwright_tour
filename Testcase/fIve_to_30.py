from playwright.sync_api import Page, expect
from playwright.sync_api import sync_playwright
import pytest
import time

@pytest.mark.parametrize("run_id", range(1, 31))  # Run 100 times
def test_example(page: Page, run_id):
    print(f"🚀 Running test iteration #{run_id}")

    # 1️⃣ Go to the website
    page.goto("https://temple-tourism-test-frontend.vercel.app/")

    # 2️⃣ Home → Book Now
    page.get_by_role("navigation").get_by_role("link", name="Home").click()
    page.get_by_role("button", name="🚐 Book Now").click()

    # 3️⃣ Select Date (example: rotate day from 1–31)
    day = (run_id % 31) + 1
    page.get_by_text("DD/MM/YYYY").click()
    page.get_by_role("spinbutton", name="Day").fill(str(day))
    page.get_by_role("spinbutton", name="Month").fill("05")
    page.get_by_role("spinbutton", name="Year").fill("2027")
    page.get_by_role("button", name="Book Now").click()

    # 4️⃣ Seat Selection
    page.get_by_role("button", name="View Seats").click()
    page.locator("label").filter(has_text="15").click()
    page.get_by_text("16").click()
    page.locator("label").filter(has_text="19").click()
    page.locator("label").filter(has_text="20").click()
    page.locator("label").filter(has_text="23").click()

    # 5️⃣ Passenger Info
    page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124601242")
    page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
    page.locator("select[name='proof']").select_option("aadhar")
    page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("789456123546")

    # Enter passenger names
    name_fields = page.locator("input[placeholder*='Enter Your Name']")
    if name_fields.count() >= 1:
        name_fields.nth(0).fill("Test One")
    if name_fields.count() >= 2:
        name_fields.nth(1).fill("Test Two")
    if name_fields.count() >= 3:
        name_fields.nth(2).fill("Test THREE")
    if name_fields.count() >= 4:
        name_fields.nth(3).fill("Test FOUR")
    if name_fields.count() >= 5:
        name_fields.nth(4).fill("Test FIVE")

    # Age
    age_fields = page.locator("input[placeholder*='Enter Your Age']")
    if age_fields.count() >= 1:
        age_fields.nth(0).fill("56")
    if age_fields.count() >= 2:
        age_fields.nth(1).fill("23")
    if age_fields.count() >= 3:
        age_fields.nth(2).fill("56")
    if age_fields.count() >= 4:
        age_fields.nth(3).fill("23")
    if age_fields.count() >= 5:
        age_fields.nth(4).fill("56")


    # Gender
    gender_dropdowns = page.locator("#root > div > div:nth-child(2) > div.container.conn > div > div.bus-layout-details > div.passenger-details > div.passenger-details-form > div.seat-proof > div:nth-child(2) > div.required-forms > div:nth-child(3) > select").all()
    if len(gender_dropdowns) >= 2:
        gender_dropdowns[0].select_option("male")
        gender_dropdowns[1].select_option("female")
        gender_dropdowns[2].select_option("male")
        gender_dropdowns[3].select_option("female")
        gender_dropdowns[4].select_option("male")


    # ✅ Terms and booking
    page.locator(".terms-container > input").check()
    page.get_by_role("button", name="Confirm Booking").click()

    page.wait_for_timeout(6000)

    # ✅ Handle frame and popup
    frame = page.frame_locator("iframe").first
    frame.locator("#nav-sidebar > div:nth-child(1) > label:nth-child(5) > div > div").click()
    page.wait_for_timeout(20000)

    with page.expect_popup() as popup_info:
        frame.locator("//*[@id='main-stack-container']/div/div/div/div/div[2]/div/div/form/div/label[2]/div").click()
    popup = popup_info.value
    popup.get_by_role("button", name="Success").click()
    page.wait_for_timeout(20000)

    print(f"✅ Test #{run_id} completed successfully")
