from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from automation.base_page import BasePage

class TimeAttendancePage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        # Store page-specific locators here
        self.add_btn_xpath = "//div[@title='Add']"

    def navigate_to_page(self):
        """
        Uses the BasePage method to navigate via the sidebar.
        Replace 'Time & Attendance Setting' and 'Attendance Policy' with the actual names.
        """
        print("Navigating to Time and Attendance Page...")
        self.navigate_sidebar("Time & Attendance Setting", "Attendance Policy")

    def click_add_btn(self):
        """
        Clicks the 'Add' button within the main_frame iframe.
        """
        print("Attempting to click 'Add' button in Time and Attendance...")
        try:
            # Switch to the iframe that contains the module content
            self.wait.until(EC.frame_to_be_available_and_switch_to_it((By.ID, "main_frame")))
            
            # Click the add button
            self.wait.until(EC.element_to_be_clickable((By.XPATH, self.add_btn_xpath))).click()
            print("Add button clicked successfully.")

            # Switch back to the main document
            self.driver.switch_to.default_content()

        except Exception as e:
            print(f"Error clicking Add button: {e}")
            self.driver.switch_to.default_content()
