import allure
from pages.base_page import BasePage
from urls import Urls
from locators.order_locators import OrderLocators
from locators.logo_locators import LogoLocator
from selenium.webdriver.support import expected_conditions as EC


class LogoPage(BasePage):
    @allure.step('Клик по кнопке "Заказать" в шапке страницы')
    def click_order_button(self):
        self.click_element(OrderLocators.ORDER_BUTTON_HEADER)

    @allure.step('Клик по логотипу "Самокат"')
    def click_scooter_logo(self):
        self.click_element(LogoLocator.SCOOTER_LOGO)

    @allure.step('Клик по логотипу "Яндекс"')
    def click_yandex_logo(self):
        self.click_element(LogoLocator.YANDEX_LOGO)

    @allure.step('Переключение на новую вкладку браузера')
    def switching_to_the_tab(self):
        self.switch_window()

    @allure.step('Ожидание загрузки страницы Дзен')
    def wait_for_page_load(self):
        self.wait_load(time=10, condition=EC.url_to_be(Urls.DZEN_PAGE))

    @allure.step('Проверка URL страницы Дзен')
    def check_dzen_url(self):
        current_url = self.get_current_url()
        assert current_url == Urls.DZEN_PAGE, \
            f"Ожидался URL: {Urls.DZEN_PAGE}, текущий URL: {current_url}"

    @allure.step('Проверка URL главной страницы Самокат')
    def check_main_page_url(self):
        current_url = self.get_current_url()
        assert current_url == Urls.MAIN_PAGE, \
            f"Ожидался URL: {Urls.MAIN_PAGE}, текущий URL: {current_url}"