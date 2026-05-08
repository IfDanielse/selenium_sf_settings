import os
from selenium.webdriver.common.by import By # helper class to select elements
from selenium.webdriver.support.ui import WebDriverWait # helper class to wait for elements
from selenium.webdriver.support import expected_conditions as EC # helper class to wait for specific conditions

def encode_forms(driver):
    print("Starting form encoding process...")
    
    # We use a wait to ensure the elements are present before we check them
    wait = WebDriverWait(driver, 10)
    
    try:
        # Check the display style of the parent <ul> that contains 'Organization Structure'
        # We use contains(text(), ...) to be safe from extra spaces
        print("Checking if submenu is visible...")
        
        # Locate the link first to find its parent <ul>
        # We find it by link text but use a wait to be sure
        org_structure_link_xpath = "//a[contains(text(), 'Organization Structure')]"
        wait.until(EC.presence_of_element_located((By.XPATH, org_structure_link_xpath)))
        
        submenu = driver.find_element(By.XPATH, f"{org_structure_link_xpath}/ancestor::ul[1]")
        
        style = submenu.get_attribute("style")
        if "display: none" in style:
            print("Submenu is hidden (display: none). Clicking 'Organization Setting' to expand...")
            # Find the "Organization Setting" link which is a sibling of this <ul>
            # Based on your HTML: <li><a>Setting</a><ul>...</ul></li>
            parent_link = driver.find_element(By.XPATH, f"{org_structure_link_xpath}/ancestor::ul[1]/preceding-sibling::a")
            parent_link.click()
            
            # Wait for the submenu to become visible
            wait.until(lambda d: "display: block" in submenu.get_attribute("style") or submenu.is_displayed())
            print("Submenu expanded.")
        else:
            print("Submenu is already visible.")

        # Now click the 'Organization Structure' link
        print("Clicking 'Organization Structure'...")
        wait.until(EC.element_to_be_clickable((By.XPATH, org_structure_link_xpath))).click()
        print("Organization Structure clicked successfully.")

    except Exception as e:
        print(f"Error during navigation: {e}")
        # If it fails, maybe try link text as a fallback
        try:
            driver.find_element(By.PARTIAL_LINK_TEXT, "Organization Structure").click()
            print("Clicked via fallback partial link text.")
        except:
            print("Fallback also failed.")

    # Next steps...
    # click add form
    # ...
