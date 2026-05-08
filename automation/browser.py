from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import os

def start_browser():
    options = Options()
    options.add_argument("--start-maximized")
    
    # Use a persistent user data directory to save your login session
    profile_path = os.path.join(os.getcwd(), "selenium_profile")
    options.add_argument(f"user-data-dir={profile_path}")
    
    driver = webdriver.Chrome(options=options)
    return driver

def attach_browser():
    """
    Connects to an existing Chrome instance running with remote debugging enabled.
    """
    options = Options()
    options.add_experimental_option("debuggerAddress", "127.0.0.1:9222")
    driver = webdriver.Chrome(options=options)
    return driver
