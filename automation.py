from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time


class RPAChallengeBot:
    def __init__(self):

        # ✅ use webdriver-manager to auto-install chromedriver
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),

        )
        self.driver.get("https://rpachallenge.com/")
        self.driver.maximize_window()

    # Click "Start" to begin the challenge
    def start_challenge(self):
        self.driver.find_element(By.TAG_NAME, "button").click()

    # Fill the form with data
    def fill_form(self, record):

        # Normalize keys in the record
        record = {k.strip(): v for k, v in record.items()}

        # Wait until at least one label is present
        wait = WebDriverWait(self.driver, 10)
        form_fields = wait.until(EC.presence_of_all_elements_located(
            (By.XPATH, "//rpa1-field//label")
        ))

        for label in form_fields:
            field_name = label.text.strip()
            input_box = label.find_element(By.XPATH, "following-sibling::input")

            if field_name in record:
                input_box.clear()
                input_box.send_keys(str(record[field_name]))

        # Submit
        self.driver.find_element(By.CSS_SELECTOR, "input[type='submit']").click()

    def quit(self):
        time.sleep(10)
        self.driver.quit()
