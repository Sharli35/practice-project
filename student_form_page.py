from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class StudentFormPage:
    URL = "https://demoqa.com/automation-practice-form"

    def __init__(self, driver):
        self.driver = driver
        self.first_name = (By.ID, "firstName")
        self.last_name = (By.ID, "lastName")
        self.email = (By.ID, "userEmail")
        self.gender_male = (By.XPATH, "//label[text()='Male']")
        self.mobile = (By.ID, "userNumber")
        self.submit_btn = (By.ID, "submit")

    def open(self):
        self.driver.get(self.URL)

    def fill_first_name(self, text):
        self.driver.find_element(*self.first_name).send_keys(text)

    def fill_last_name(self, text):
        self.driver.find_element(*self.last_name).send_keys(text)

    def fill_email(self, text):
        self.driver.find_element(*self.email).send_keys(text)

    def select_gender(self):
        self.driver.find_element(*self.gender_male).click()

    def fill_mobile(self, text):
        self.driver.find_element(*self.mobile).send_keys(text)

    def submit(self):
        element = self.driver.find_element(*self.submit_btn)
        self.driver.execute_script("arguments[0].click();", element)