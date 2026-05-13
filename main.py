# pyrefly: ignore [missing-import]
from automation.browser import start_browser, attach_browser
from automation.login_workplaze import login_workplaze
from automation.org_structure import OrganizationStructurePage
from automation.func_auth import FunctionAuthorizationPage
import os
from dotenv import load_dotenv
# pyrefly: ignore [missing-import]
from selenium.webdriver.common.by import By

def main():
    load_dotenv()
    
    driver = attach_browser()
    
    # Navigate to the straight URL (settings page)
    settings_url = os.getenv("WEBSITE_URL_SETTING")
    print(f"Navigating to: {settings_url}")
    driver.get(settings_url)

    # Check if we are redirected to the login page
    try:
        if driver.find_elements(By.ID, "userName"):
            print("Session expired or not found. Logging in...")
            login_workplaze(driver)
        else:
            print("Session found! Proceeding directly to encoding.")
    except Exception:
        print("Already logged in. Proceeding to encoding.")

    # --- OOP Form Automation ---
    
    # Initialize the specific page object
    func_auth_page = FunctionAuthorizationPage(driver)
    
    # 1. Navigate to the page (this uses the BasePage logic)
    func_auth_page.navigate_to_page()
    
    # 2. Perform page-specific actionsq    
    # --- End of OOP Automation ---
    
    input("Form encoding complete. Press Enter to close...")
    driver.quit()

if __name__ == "__main__":
    main()
