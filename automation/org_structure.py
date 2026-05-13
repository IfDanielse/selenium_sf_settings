# pyrefly: ignore [missing-import]
from selenium.webdriver.common.by import By
# pyrefly: ignore [missing-import]
from selenium.webdriver.support.ui import WebDriverWait
# pyrefly: ignore [missing-import]
from selenium.webdriver.support import expected_conditions as EC
from automation.base_page import BasePage

class OrganizationStructurePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Store page-specific locators here
        self.add_form_btn_xpath = "//div[@title='Add']"

    def navigate_to_page(self):
        """
        Uses the BasePage method to navigate via the sidebar.
        """
        print("Navigating to Organization Structure Page...")
        self.navigate_sidebar("Organization Setting", "Organization Structure")

    def click_add_form(self):
        """
        Clicks the 'Add' button on the Organization Structure page.
        """
        print("Attempting to click 'Add' button...")
        try:
            # 1. Switch to the iframe that contains the form content
            # Workplaze uses an iframe (usually 'main_frame') for its modules
            self.wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "main_frame")))
            print("Switched to 'main_frame'.")

            # 2. Wait for the add button to be clickable inside the frame
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_form_btn_xpath))).click()
            print("Add button clicked successfully.")

            # 3. Switch back to the main document
            self.driver.switch_to.default_content()

        except Exception as e:
            print(f"Error clicking Add button: {e}")
            # Ensure we switch back even on error
            self.driver.switch_to.default_content()