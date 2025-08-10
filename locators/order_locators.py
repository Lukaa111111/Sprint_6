from selenium.webdriver.common.by import By

class OrderLocators:
    
    COOKIE_ACCEPT = (By.ID, "rcc-confirm-button")

   
    ORDER_BUTTON_HEADER = (By.XPATH, "//button[contains(@class, 'Button_Button') and text()='Заказать']")  # Без изменений
    ORDER_CENTER_BUTTON = (By.XPATH, "//button[contains(@class, 'Button_Middle') and text()='Заказать']")  # Без изменений

    
    NAME = (By.XPATH, "//input[contains(@placeholder, 'Имя')]") 
    LAST_NAME = (By.XPATH, "//input[contains(@placeholder, 'Фамилия')]")  
    ADDRESS = (By.XPATH, "//input[contains(@placeholder, 'Адрес: куда привезти')]") 
    METRO = (By.CSS_SELECTOR, ".select-search__input")  
    LIST_STATION = (By.CSS_SELECTOR, "li.select-search__row")  
    NUMBER = (By.XPATH, "//input[contains(@placeholder, 'Телефон')]")  
    NEXT_BUTTON = (By.XPATH, "//button[text()='Далее']")  
    DATE_DELIVERY = (By.XPATH, "//input[@placeholder='* Когда привезти самокат']")  
    RENT_TIME = (By.XPATH, "//div[contains(text(), 'Срок аренды')]")  
    SELECT_RENT_TIME = (By.XPATH, "//div[text()='{}']") 
    BLACK_COLOR_CHECKBOX = (By.ID, "black")  
    GREY_COLOR_CHECKBOX = (By.ID, "grey")  
    COMMENT = (By.XPATH, "//input[@placeholder='Комментарий для курьера']")  
    ORDER_BUTTON = (By.XPATH, "//button[text()='Заказать' and contains(@class, 'Button_Middle')]")  

    
    YES_BUTTON = (By.XPATH, "//button[text()='Да']")
    ORDER_COMPLETED = (By.XPATH, "//div[contains(text(), 'Заказ оформлен')]")