import allure
from selenium.webdriver.common.action_chains import ActionChains
from pages.base_page import BasePage
from locators.order_locators import OrderLocators


class OrderPage(BasePage):
    @allure.step('Принятие куки')
    def click_cookie_accept(self):
        self.click_element(OrderLocators.COOKIE_ACCEPT)

    @allure.step("Клик по кнопке 'Заказать' в шапке страницы")
    def click_top_button(self):
        self.click_element(OrderLocators.ORDER_BUTTON_HEADER)

    @allure.step("Клик по кнопке 'Заказать' в центре страницы")
    def click_centre_button(self):
        # Добавляем прокрутку и ожидание перед кликом
        self.scroll_element(OrderLocators.ORDER_CENTER_BUTTON)
        element = self.find_elements(OrderLocators.ORDER_CENTER_BUTTON)
        ActionChains(self.driver).move_to_element(element).click().perform()

    @allure.step("Заполнение поля 'Имя' значением '{name}'")
    def user_name(self, name):
        self.send_text(OrderLocators.NAME, name)

    @allure.step("Заполнение поля 'Фамилия' значением '{last_name}'")
    def user_last_name(self, last_name):
        self.send_text(OrderLocators.LAST_NAME, last_name)

    @allure.step("Заполнение поля 'Адрес' значением '{address}'")
    def user_address(self, address):
        self.send_text(OrderLocators.ADDRESS, address)

    @allure.step("Выбор станции метро '{metro}'")
    def metro(self, metro):
        self.send_text(OrderLocators.METRO, metro)
        self.click_element(OrderLocators.LIST_STATION)

    @allure.step("Заполнение поля 'Телефон' значением '{phone}'")
    def user_phone(self, phone):
        self.send_text(OrderLocators.NUMBER, phone)

    @allure.step("Клик по кнопке 'Далее'")
    def click_next_button(self):
        self.click_element(OrderLocators.NEXT_BUTTON)

    @allure.step("Указание даты доставки '{data}'")
    def date_of_delivery(self, data):
        self.send_date(OrderLocators.DATE_DELIVERY, data)

    @allure.step("Выбор срока аренды: {day} дней")
    def rental_time(self, day):
        self.click_element(OrderLocators.RENT_TIME)
        select_rent_time_locator = (OrderLocators.SELECT_RENT_TIME[0], OrderLocators.SELECT_RENT_TIME[1].format(day))
        self.click_element(select_rent_time_locator)

    @allure.step("Выбор цвета: {color}")
    def checkbox_color(self, color):
        if color == 'чёрный жемчуг':
            self.click_element(OrderLocators.BLACK_COLOR_CHECKBOX)
        elif color == 'серая безысходность':
            self.click_element(OrderLocators.GREY_COLOR_CHECKBOX)

    @allure.step("Добавление комментария: '{comment}'")
    def enter_comment(self, comment):
        self.send_text(OrderLocators.COMMENT, comment)

    @allure.step("Подтверждение заказа")
    def click_order_button(self):
        self.click_element(OrderLocators.ORDER_BUTTON)

    @allure.step("Подтверждение оформления заказа")
    def click_confirmation_button(self):
        self.click_element(OrderLocators.YES_BUTTON)

    @allure.step("Проверка успешного оформления заказа")
    def confirmation_window(self):
        text = self.get_text(OrderLocators.ORDER_COMPLETED)
        assert 'Заказ оформлен' in text

    @allure.step("Выполнение полного сценария оформления заказа")
    def user_rent_order(self, name, last_name, address, metro, number, delivery_date, rent_days, colour, comment):
        self.click_cookie_accept()
        self.user_name(name)
        self.user_last_name(last_name)
        self.user_address(address)
        self.metro(metro)
        self.user_phone(number)
        self.click_next_button()
        self.date_of_delivery(delivery_date)
        self.rental_time(rent_days)
        self.checkbox_color(colour)
        self.enter_comment(comment)
        self.click_order_button()
        self.click_confirmation_button()