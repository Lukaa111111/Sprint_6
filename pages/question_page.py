from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.question_locators import QuestionLocator
import allure


class QuestionPage(BasePage):
    @allure.step('Принять куки')
    def click_cookie_accept(self):
        self.click_element(QuestionLocator.COOKIE_ACCEPT)

    @allure.step('Прокрутить страницу к списку вопросов')
    def scroll_question_list(self):
        self.scroll_element(QuestionLocator.QUESTION_LIST)

    @allure.step('Получить текст вопроса №{index}')
    def get_question(self, index):
        question_locator = (QuestionLocator.QUESTION[0], QuestionLocator.QUESTION[1].format(index))
        self.wait_load(time=10, condition=EC.visibility_of_element_located, locator=question_locator)
        return self.get_text(question_locator)

    @allure.step('Получить текст ответа на вопрос №{index}')
    def get_answer(self, index):
        # Шаг 1: Клик по вопросу
        with allure.step(f'Клик по вопросу №{index}'):
            question_locator = (QuestionLocator.QUESTION[0], QuestionLocator.QUESTION[1].format(index))
            self.wait_load(time=10, condition=EC.element_to_be_clickable, locator=question_locator)
            self.click_element(question_locator)
        
        # Шаг 2: Получение ответа
        with allure.step(f'Получение ответа на вопрос №{index}'):
            answer_locator = (QuestionLocator.ANSWER[0], QuestionLocator.ANSWER[1].format(index))
            self.wait_load(time=10, condition=EC.visibility_of_element_located, locator=answer_locator)
            return self.get_text(answer_locator)