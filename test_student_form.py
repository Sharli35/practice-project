import allure
from faker import Faker
from student_form_page import StudentFormPage

fake = Faker()

@allure.title("Проверка отправки формы регистрации")
@allure.description("Мой автотест для проверки работы формы на сайте DemoQA")
def test_submit_student_form(browser):
    page = StudentFormPage(browser)
    page.open()
    page.fill_first_name(fake.first_name())
    page.fill_last_name(fake.last_name())
    page.fill_email(fake.email())
    page.select_gender()
    page.fill_mobile("9991234567")
    page.submit()