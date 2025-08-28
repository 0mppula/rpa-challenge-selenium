from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time


class RPAChallengeBot:
    def __init__(self):

        # ✅ use webdriver-manager to auto-install chromedriver
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),

        )
        self.driver.get("https://rpachallenge.com/")
        self.driver.maximize_window()

    # Simulate clicking the "Start" button
    def start_challenge(self):
        time.sleep(3)

    def quit(self):
        time.sleep(3)
        self.driver.quit()
