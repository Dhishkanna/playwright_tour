import re
from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    # 1️⃣ Go to the website
    page.goto("https://temple-tourism-test-frontend.vercel.app/")

    # 2️⃣ Home → Book Now
    page.get_by_role("navigation").get_by_role("link", name="Home").click()
    page.get_by_role("button", name="🚐 Book Now").click()

    # 3️⃣ Select Date
    page.get_by_text("DD/MM/YYYY").click()
    page.get_by_role("spinbutton", name="Day").fill("31")
    page.get_by_role("spinbutton", name="Month").fill("12")
    page.get_by_role("spinbutton", name="Year").fill("2025")
    page.get_by_role("button", name="Book Now").click()

    # 4️⃣ Seat Selection
    page.get_by_role("button", name="View Seats").click()
    page.locator("label").filter(has_text="15").click()
    page.get_by_text("16").click()

    # 5️⃣ Passenger Info
    page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124601242")
    page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
    page.locator("select[name='proof']").select_option("aadhar")
    page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("789456123546")

    page.wait_for_timeout(2000)

    # ⚙️ FIX: The "Enter Your Name" fields are not matched by role name.
    # Let's use flexible CSS selector for these.
    name_fields = page.locator("input[placeholder*='Enter Your Name']")
    if name_fields.count() >= 1:
        name_fields.nth(0).fill("Test One")
    if name_fields.count() >= 2:
        name_fields.nth(1).fill("Test Two")

    # ⚙️ Age fields (same logic)
    age_fields = page.locator("input[placeholder*='Enter Your Age']")
    if age_fields.count() >= 1:
        age_fields.nth(0).fill("56")
    if age_fields.count() >= 2:
        age_fields.nth(1).fill("23")

    # ⚙️ Gender dropdowns (safe select)
    gender_dropdowns = page.locator("select").all()
    if len(gender_dropdowns) >= 2:
        gender_dropdowns[0].select_option("male")
        gender_dropdowns[1].select_option("female")

    # ✅ Agree to terms
    # page.locator(".terms-container > input").check()
    page.locator("//*[@id='root']/div/div[2]/div[3]/div/div[3]/div[2]/div[2]/div[5]/div/input").click()
    # ✅ Confirm booking
    page.get_by_role("button", name="Confirm Booking").click()

    page.wait_for_timeout(90000)

    # ✅ Click "Wallet"
    # page.get_by_text("Wallet").click()
    # page.locator("//*[@id='nav-sidebar']/div[1]/label[5]/div/div").click()
    # page.locator("[data-value='wallet']").click()
    # page.wait_for_selector("[data-value='wallet']", state="visible", timeout=60000)
    # page.locator("[data-value='wallet']").click()

    page.wait_for_timeout(4000)

    # ✅ Click "Airtel Payments Bank"
    # page.get_by_text("Airtel Payments Bank").click()
    page.locator("//*[@id='main-stack-container']/div/div/div/div/div[2]/div/div/form/div/label[2]/div/div/div/div/span").Click()
    # page.locator("//*[@id='main-stack-container']/div/div/div/div/div[2]/div/div/form/div/label[2]/div").Click()

    page.wait_for_timeout(90000)

    # # ⚙️ Payment iframe handling
    # page.wait_for_timeout(9000)
    #
    # frame = page.frame_locator("iframe").first
    # page.wait_for_timeout(5000)
    # frame.locator("label:nth-child(4) > .bg-surface-25 > .relative").click()
    # frame.locator(
    #     ".bg-surface-25.px-2.py-2.transition-all.duration-300.ease-in-out.empty\\:hidden."
    #     "focus-visible\\:border-solid.focus-visible\\:border-opacity-100.peer-checked\\:bg-surface."
    #     "extra-light-theme\\:bg-surface-600\\/10.rounded-tr-lg > .relative"
    # ).click()
    #
    # # ✅ Expect popup (Airtel Payment)
    # with page.expect_popup() as popup_info:
    #     frame.get_by_role("button", name="Airtel Payments Bank Airtel").click()
    #
    # popup = popup_info.value
    # popup.get_by_role("button", name="Success").click()
    #
    # # ✅ Expect download
    # with page.expect_download() as download_info:
    #     page.goto("https://temple-tourism-test-frontend.vercel.app/")
    #
    # download = download_info.value
    # print("Download complete:", download.path())

    # ✅ Confirm booking
    # page.get_by_role("button", name="Confirm Booking").click()
    #
    # # 🕒 Wait for iframe to load
    # page.wait_for_timeout(5000)  # short wait to let payment iframe appear
    #
    # # ✅ Wait until iframe is visible in the DOM
    # page.wait_for_selector("iframe", timeout=3000)
    #
    # # Get iframe locator (safer than .first)
    # frame = page.frame_locator("iframe")
    #
    # # 🕒 Wait for the label element inside iframe to appear before clicking
    # frame.locator("label:nth-child(4) > .bg-surface-25 > .relative").wait_for(state="visible", timeout=30000)
    #
    # # ✅ Now click it safely
    # frame.locator("label:nth-child(4) > .bg-surface-25 > .relative").click()
    #
    # # 🕒 Optional: wait for next element
    # frame.locator(
    #     ".bg-surface-25.px-2.py-2.transition-all.duration-300.ease-in-out.empty\\:hidden."
    #     "focus-visible\\:border-solid.focus-visible\\:border-opacity-100.peer-checked\\:bg-surface."
    #     "extra-light-theme\\:bg-surface-600\\/10.rounded-tr-lg > .relative"
    # ).wait_for(state="visible", timeout=30000)
    # frame.locator(
    #     ".bg-surface-25.px-2.py-2.transition-all.duration-300.ease-in-out.empty\\:hidden."
    #     "focus-visible\\:border-solid.focus-visible\\:border-opacity-100.peer-checked\\:bg-surface."
    #     "extra-light-theme\\:bg-surface-600\\/10.rounded-tr-lg > .relative"
    # ).click()
    #
    # # ✅ Handle payment popup
    # with page.expect_popup() as popup_info:
    #     frame.get_by_role("button", name="Airtel Payments Bank Airtel").click()
    #
    # popup = popup_info.value
    # popup.get_by_role("button", name="Success").click()
    #
    # # ✅ Wait for redirect


    # page.locator("iframe").content_frame.locator("label:nth-child(5) > .bg-surface-25 > .relative").click()
    # page.locator("iframe").content_frame.locator(
    #     ".relative.flex.min-h-12.cursor-pointer.items-center.gap-3.px-4.py-3.focus\\:border-on-surface.focus\\:border-opacity-10.d\\:gap-4.d\\:py-4.\\!px-2.text-on-surface.transition-all.hover\\:rounded-lg.hover\\:bg-surface.peer-checked\\:bg-surface.bg-surface").click()
    # with page.expect_popup() as page2_info:
    #     page.locator("iframe").content_frame.get_by_role("button", name="Airtel Payments Bank Airtel").click()
    # page2 = page2_info.value
    # page2.get_by_role("button", name="Success").click()
    # with page.expect_download() as download1_info:
    #     page.goto("https://temple-tourism-test-frontend.vercel.app/")
    # download1 = download1_info.value



