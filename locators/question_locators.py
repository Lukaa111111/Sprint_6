from selenium.webdriver.common.by import By

class QuestionLocator:
    QUESTION = (By.XPATH, "(//*[contains(@class, 'accordion__button')])[{}]") 
    ANSWER = (By.XPATH, "(//*[contains(@class, 'accordion__panel') and not(contains(@class, 'hidden'))])[{}]")  # Добавила проверку на видимость
    QUESTION_LIST = (By.CSS_SELECTOR, ".accordion")  
    COOKIE_ACCEPT = (By.XPATH, "//button[contains(text(), 'привыкли')]") 