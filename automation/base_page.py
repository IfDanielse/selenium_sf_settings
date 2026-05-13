# pyrefly: ignore [missing-import]
from selenium.webdriver.common.by import By
# pyrefly: ignore [missing-import]
from selenium.webdriver.support.ui import WebDriverWait
# pyrefly: ignore [missing-import]
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def navigate_sidebar(self, *menu_path):
        """
        Navigates the sidebar by expanding each level in the menu_path if needed.
        """
        print(f"Navigating sidebar: {' -> '.join(menu_path)}")
        
        try:
            for i, menu_text in enumerate(menu_path):
                is_last = (i == len(menu_path) - 1)
                
                # XPath to find the link containing the text
                link_xpath = f"//a[contains(text(), '{menu_text}')]"
                self.wait.until(EC.presence_of_element_located((By.XPATH, link_xpath)))
                link_element = self.driver.find_element(By.XPATH, link_xpath)

                if not is_last:
                    # For intermediate levels, check if they need expanding
                    # We check if the associated <ul> is hidden
                    try:
                        # The <ul> is usually a sibling or nested within the same parent
                        parent_li = self.driver.find_element(By.XPATH, f"{link_xpath}/parent::li")
                        child_ul = parent_li.find_element(By.TAG_NAME, "ul")
                        style = child_ul.get_attribute("style")
                        
                        if "display: none" in style or not child_ul.is_displayed():
                            print(f"Expanding '{menu_text}'...")
                            link_element.click()
                            # Wait for expansion
                            self.wait.until(lambda d: child_ul.is_displayed() or "display: block" in child_ul.get_attribute("style"))
                        else:
                            print(f"'{menu_text}' is already expanded.")
                    except Exception:
                        # If no <ul> found or error checking visibility, just click it to be safe
                        print(f"Clicking '{menu_text}' to expand (default)...")
                        link_element.click()
                else:
                    # Final target
                    print(f"Clicking final target: '{menu_text}'...")
                    self.wait.until(EC.element_to_be_clickable((By.XPATH, link_xpath))).click()
                    print(f"Successfully clicked '{menu_text}'.")

        except Exception as e:
            print(f"Error during sidebar navigation: {e}")
            # Fallback to partial link text for the last item
            try:
                last_item = menu_path[-1]
                self.driver.find_element(By.PARTIAL_LINK_TEXT, last_item).click()
                print(f"Clicked '{last_item}' via fallback.")
            except Exception as fallback_e:
                print(f"Fallback also failed: {fallback_e}")
