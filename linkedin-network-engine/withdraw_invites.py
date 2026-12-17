import re
import time
import traceback
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Configure how many minutes an invite must sit unaccepted before withdrawing
MIN_AGE_MINUTES = 5

driver = webdriver.Chrome()


def is_older_than_threshold(time_text: str, min_minutes: int) -> bool:
    """Parses LinkedIn's relative timestamp strings (e.g., 'Sent 6 minutes ago')."""
    text = time_text.lower().strip()

    # Too recent
    if "just now" in text or "second" in text:
        return False

    # Check exact minutes (e.g., "Sent 5 minutes ago" or "Sent 12 minutes ago")
    minute_match = re.search(r"(\d+)\s+minute", text)
    if minute_match:
        minutes_elapsed = int(minute_match.group(1))
        return minutes_elapsed >= min_minutes

    # Catch anything older that rolled over into hours, days, weeks, or months
    older_units = ["hour", "day", "week", "month", "year"]
    if any(unit in text for unit in older_units):
        return True

    return False


try:
    # Open LinkedIn Sent Invitations Manager directly
    driver.get("https://linkedin.com")

    print("\n--- ACTION REQUIRED ---")
    print("1. Log into LinkedIn in the Chrome window (complete any 2FA/CAPTCHA).")
    print("2. Ensure you are on the 'Sent' invitations list (People tab).")
    input(
        "3. Once you see your list of sent invitations with 'Withdraw' buttons, press ENTER here to start..."
    )

    total_withdrawn = 0
    empty_cycles = 0

    while True:
        # Locate all invitation list cards currently rendered in the DOM
        invite_cards = driver.find_elements(
            By.XPATH, "//li[contains(@class, 'invitation-card')]"
        )

        # Fallback selector in case LinkedIn uses generic list items inside the scaffold main area
        if not invite_cards:
            invite_cards = driver.find_elements(
                By.XPATH,
                "//main//ul/li[.//button[.//span[normalize-space()='Withdraw']]]",
            )

        withdrew_in_this_pass = False

        for card in invite_cards:
            try:
                card_text = card.text

                # Look for the timestamp line inside the card text
                time_line = ""
                for line in card_text.splitlines():
                    if "sent " in line.lower() or "ago" in line.lower():
                        time_line = line
                        break

                if not time_line or not is_older_than_threshold(
                    time_line, MIN_AGE_MINUTES
                ):
                    continue

                # Find the 'Withdraw' button inside this specific eligible card
                withdraw_btn = card.find_element(
                    By.XPATH, ".//button[.//span[normalize-space()='Withdraw']]"
                )

                if not (withdraw_btn.is_displayed() and withdraw_btn.is_enabled()):
                    continue

                # Scroll the button into center view to avoid sticky header overlap
                driver.execute_script(
                    "arguments[0].scrollIntoView({block: 'center'});", withdraw_btn
                )
                time.sleep(0.6)

                try:
                    withdraw_btn.click()
                except Exception:
                    driver.execute_script("arguments[0].click();", withdraw_btn)

                # Wait for LinkedIn's confirmation modal and click the confirm 'Withdraw' button
                confirm_btn = WebDriverWait(driver, 5).until(
                    EC.element_to_be_clickable(
                        (
                            By.XPATH,
                            "//div[contains(@class, 'artdeco-modal')]//button[.//span[normalize-space()='Withdraw']]",
                        )
                    )
                )
                time.sleep(0.4)
                try:
                    confirm_btn.click()
                except Exception:
                    driver.execute_script("arguments[0].click();", confirm_btn)

                total_withdrawn += 1
                withdrew_in_this_pass = True
                empty_cycles = 0
                print(
                    f"[{total_withdrawn}] Withdrew invitation ({time_line.strip()})."
                )

                # Short pause to let the DOM remove the card and avoid rate limits
                time.sleep(1.5)

                # Break inner loop to re-fetch fresh DOM elements after card removal
                break

            except Exception:
                # Skip cards that shift or refresh mid-iteration
                continue

        if not withdrew_in_this_pass:
            empty_cycles += 1
            print(
                f"No eligible invites found on current view. Scrolling / waiting ({empty_cycles}/5)..."
            )

            # Scroll down to load older sent invitations if paginated/lazy-loaded
            driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            time.sleep(3)

            if empty_cycles >= 5:
                print(
                    "\nFinished scanning sent invitations (no more invites older than 5 minutes found)."
                )
                break

except KeyboardInterrupt:
    print(f"\nScript stopped by user. Total invitations withdrawn: {total_withdrawn}")
except Exception:
    print("\n--- DETAILED ERROR ---")
    traceback.print_exc()
finally:
    input("\nPress Enter in this terminal to close the browser...")
    driver.quit()
