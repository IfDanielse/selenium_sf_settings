import os
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

def login_workplaze(driver):
    # The page takes a while to load, so we use a long wait (60 seconds)
    wait = WebDriverWait(driver, 120)
    
    print("Waiting for login page to load...")
    # Find the username field by ID 'userName'
    username_box = driver.find_element(By.ID, "userName")
    print(f' Username: {os.getenv("LOGIN_USERNAME")}')
    input("Press Enter to continue...")

    
    # Type the username from environment variables
    username_box.send_keys(os.getenv("LOGIN_USERNAME"))

    # Find the password field by ID 'password'
    password_box = driver.find_element(By.ID, "password")
    
    # Type the password from environment variables
    password_box.send_keys(os.getenv("LOGIN_PASSWORD"))
    print(f' Password: {os.getenv("LOGIN_PASSWORD")}')
    
    # Find and click the login button
    # The subagent identified 'button.login-button' as the selector
    login_button = driver.find_element(By.CSS_SELECTOR, "button.login-button")
    login_button.click()
    
    print("Login form submitted.")
