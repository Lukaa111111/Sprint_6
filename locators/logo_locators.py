from selenium.webdriver.common.by import By

class LogoLocator:
    YANDEX_LOGO = [By.XPATH, '//a[contains(@href, "yandex.ru")]'] 
    SCOOTER_LOGO = [By.CSS_SELECTOR, 'a[href="/"] img'] 