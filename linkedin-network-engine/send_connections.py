from selenium import webdriver
from selenium.webdriver.common.by import By
import traceback
import time

driver = webdriver.Chrome()

try:
    # Open LinkedIn login page
    driver.get("https://linkedin.com")

    print("\n--- ACTION REQUIRED ---")
    print("1. Log into LinkedIn in the Chrome window (complete any 2FA/CAPTCHA).")
    print("2. Click on 'My Network' in the top bar (or open a 'Show all' suggestions modal).")
    input("3. Once you see the grid of people with 'Connect' buttons, press ENTER here to start...")

    empty_scrolls = 0
    total_sent = 0

    while True:
        # Find all visible 'Connect' buttons currently loaded on screen
        connect_buttons = driver.find_elements(
            By.XPATH,
            "//button[.//span[normalize-space()='Connect']]"
        )

        if connect_buttons:
            empty_scrolls = 0  # Reset counter when buttons are found
            print(f"Found {len(connect_buttons)} 'Connect' buttons on screen. Processing...")

            for button in connect_buttons:
                try:
                    # Ensure the button is still displayed and enabled
                    if not (button.is_displayed() and button.is_enabled()):
                        continue

                    # Scroll button to the center so the top nav bar doesn't block it
                    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", button)
                    time.sleep(0.8)

                    try:
                        button.click()
                    except Exception:
                        driver.execute_script("arguments[0].click();", button)

                    total_sent += 1
                    print(f"[{total_sent}] Connection request sent.")
                    time.sleep(1.5)  # Short pause to avoid rapid-click rate limits

                except Exception as button_error:
                    print(f"Skipped a button: {button_error}")

        else:
            empty_scrolls += 1
            print(f"No new 'Connect' buttons visible. Scrolling down ({empty_scrolls}/5)...")

        # Scroll down to trigger infinite loading for the next batch of suggestions
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(3)

        # If you clicked 'Show all' on a specific section, LinkedIn opens an inner scrollable modal.
        # This also scrolls any open modal container if one exists.
        driver.execute_script("""
            const modal = document.querySelector('.artdeco-modal__content');
            if (modal) { modal.scrollTop = modal.scrollHeight; }
        """)
        time.sleep(2)

        # Stop automatically if 5 consecutive scrolls load no new buttons
        if empty_scrolls >= 5:
            print("\nReached the end of available suggestions (no new buttons loaded after 5 scrolls).")
            break

except KeyboardInterrupt:
    print(f"\nScript stopped by user. Total requests sent: {total_sent}")
except Exception:
    print("\n--- DETAILED ERROR ---")
    traceback.print_exc()
finally:
    input("\nPress Enter in this terminal to close the browser...")
    driver.quit()
