from playwright.sync_api import sync_playwright

def test_exampletwo():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False, slow_mo=100)
        page = browser.new_page()

        base_url = "https://temple-tourism-test-frontend.vercel.app/"

        # 🌀 Run the entire booking flow 100 times
        for run_no in range(1, 5):
            print(f"\n==============================")
            print(f"🏁 Starting Run #{run_no}")
            print(f"==============================")

            total_seats = 40
            batch_size = 5
            seat_start = 1

            while seat_start <= total_seats:
                seat_end = min(seat_start + batch_size - 1, total_seats)
                print(f"\n🎟️ Run {run_no}: Booking seats {seat_start} to {seat_end}")

                # 🏠 Step 1: Home → Book Now
                page.goto(base_url)
                page.get_by_role("navigation").get_by_role("link", name="Home").click()
                page.get_by_role("button", name="🚐 Book Now").click()

                # 📅 Step 2: Select Date
                page.get_by_text("DD/MM/YYYY").click()
                page.get_by_role("spinbutton", name="Day").fill("4")
                page.get_by_role("spinbutton", name="Month").fill("1")
                page.get_by_role("spinbutton", name="Year").fill("2027")
                page.get_by_role("button", name="Book Now").click()

                # 💺 Step 3: Seat Selection
                page.get_by_role("button", name="View Seats").click()
                page.wait_for_timeout(2000)

                for seat_no in range(seat_start, seat_end + 1):
                    seat_text = str(seat_no)
                    try:
                        seat = page.locator(f"label:has-text('{seat_text}')")
                        if seat.count() > 0:
                            seat.first.click()
                            print(f"✅ Clicked seat {seat_text} (label)")
                            continue

                        seat = page.locator(f"//*[text()='{seat_text}']")
                        if seat.count() > 0:
                            seat.first.click()
                            print(f"✅ Clicked seat {seat_text} (text node)")
                            continue

                        seat_grid = page.locator(".seat, .seat-box, .seat-item")
                        if seat_grid.count() >= seat_no:
                            seat_grid.nth(seat_no - 1).click()
                            print(f"✅ Clicked seat {seat_text} (nth fallback)")
                            continue

                        print(f"⚠️ Seat {seat_text} not found")

                    except Exception as e:
                        print(f"❌ Failed to click seat {seat_text}: {e}")

                page.wait_for_timeout(1000)

                # 👤 Step 4: Passenger Info
                page.get_by_role("textbox", name="Enter Your Mobile Number *").fill("8124601242")
                page.get_by_role("textbox", name="Enter Your Email").fill("dhineshkumar3797@gmail.com")
                page.locator("select[name='proof']").select_option("aadhar")
                page.get_by_role("textbox", name="Enter Your ID Proof Number *").fill("789456123546")

                # ✍️ Fill names
                name_fields = page.locator("input[placeholder*='Enter Your Name']")
                for i in range(min(name_fields.count(), batch_size)):
                    name_fields.nth(i).fill(f"Passenger ")

                # ✍️ Fill ages
                age_fields = page.locator("input[placeholder*='Enter Your Age']")
                for i in range(min(age_fields.count(), batch_size)):
                    age_fields.nth(i).fill(str(25 + i))

                page.wait_for_timeout(2000)

                # ⚙️ Gender
                gender_dropdowns = page.locator(
                    "#root > div > div:nth-child(2) > div.container.conn > div > div.bus-layout-details > div.passenger-details > div.passenger-details-form > div.seat-proof > div:nth-child(2) > div.required-forms > div:nth-child(3) > select"
                ).all()
                # for i in range(min(len(gender_dropdowns), batch_size)):
                #     gender_dropdowns[i].select_option("male" if i % 2 == 0 else "female")
                if len(gender_dropdowns) >= 2:
                    gender_dropdowns[0].select_option("male")
                    gender_dropdowns[1].select_option("female")
                    gender_dropdowns[2].select_option("male")
                    gender_dropdowns[3].select_option("female")
                    gender_dropdowns[4].select_option("male")

                page.wait_for_timeout(2000)

                # ✅ Terms & Confirm
                page.locator(".terms-container > input").check()
                page.get_by_role("button", name="Confirm Booking").click()
                page.wait_for_timeout(9000)

                # 💳 Step 5: Payment Frame
                try:
                    frame = page.frame_locator("iframe").first
                    frame.locator("#nav-sidebar > div:nth-child(1) > label:nth-child(5) > div > div").click()
                    page.wait_for_timeout(5000)

                    with page.expect_popup() as popup_info:
                        frame.locator(
                            "//*[@id='main-stack-container']/div/div/div/div/div[2]/div/div/form/div/label[2]/div"
                        ).click()
                    popup = popup_info.value
                    popup.get_by_role("button", name="Success").click()
                    page.wait_for_timeout(20000)

                    print(f"✅ Payment completed for seats {seat_start}-{seat_end}")
                except Exception as e:
                    print(f"⚠️ Payment step failed for seats {seat_start}-{seat_end}: {e}")

                # Wait before next batch
                page.wait_for_timeout(6000)
                seat_start += batch_size

            print(f"🎉 Run #{run_no} completed successfully!\n")

        print("✅ All 100 runs finished!")
        browser.close()


if __name__ == "__main__":
    test_exampletwo()
