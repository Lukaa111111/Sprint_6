from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import allure


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step("Поиск элемента по локатору {locator}")
    def find_elements(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Клик по элементу {locator}")
    def click_element(self, locator):
        self.find_elements(locator).click()

    @allure.step("Ожидание условия")
    def wait_load(self, time=10, condition=None, locator=None):
        if locator is not None and condition is not None:
            WebDriverWait(self.driver, time).until(condition(locator))
        elif condition is not None:
            WebDriverWait(self.driver, time).until(condition)
        else:
            raise ValueError("Необходимо указать либо condition, либо condition и locator")

    @allure.step("Ввод текста '{text}' в элемент {locator}")
    def send_text(self, locator, text):
        element = self.find_elements(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Переключение на новое окно")
    def switch_window(self):
        self.driver.switch_to.window(self.driver.window_handles[1])

    @allure.step("Получение текста из элемента {locator}")
    def get_text(self, locator):
        return self.find_elements(locator).text

    @allure.step("Прокрутка к элементу {locator}")
    def scroll_element(self, locator):
        element = self.find_elements(locator)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)

    @allure.step("Получение текущего URL")
    def get_current_url(self):
        return self.driver.current_url

    @allure.step("Ввод даты '{date}' в элемент {locator}")
    def send_date(self, locator, date):
        element = self.find_elements(locator)
        element.clear()
        element.send_keys(date, Keys.ENTER)