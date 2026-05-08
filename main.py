from automation.browser import start_browser, attach_browser
from automation.login_workplaze import login_workplaze
from automation.org_structure import encode_forms
import os
from dotenv import load_dotenv
from selenium.webdriver.common.by import By

def main():
    load_dotenv()
    
    driver = attach_browser()
    
    # Navigate to the straight URL (settings page)
    settings_url = os.getenv("WEBSITE_URL_SETTING")
    print(f"Navigating to: {settings_url}")
    driver.get(settings_url)

    # Check if we are redirected to the login page
    # If the 'userName' field exists, it means we need to log in
    try:
        if driver.find_elements(By.ID, "userName"):
            print("Session expired or not found. Logging in...")
            login_workplaze(driver)
        else:
            print("Session found! Proceeding directly to encoding.")
    except Exception:
        print("Already logged in. Proceeding to encoding.")

    # Now run the form encoding
    encode_forms(driver)
    
    input("Form encoding complete. Press Enter to close...")
    driver.quit()

if __name__ == "__main__":
    main()
