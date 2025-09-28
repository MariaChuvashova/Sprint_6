import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators

class MainPage(BasePage):
    @allure.step('Принять куки')
    def accept_cookies(self):
        self.click_element(MainPageLocators.COOKIE_BUTTON)

    @allure.step('Кликнуть на вопрос с индексом {index}')
    def click_question(self, index):
        question_locator = self.get_question_locator(index)
        self.scroll_to_element(question_locator)
        self.click_element(question_locator)

    @allure.step('Получить текст ответа для вопроса {index}')
    def get_answer_text(self, index):
        answer_locator = self.get_answer_locator(index)
        return self.get_element_text(answer_locator)

    @allure.step('Получить локатор вопроса по индексу {index}')
    def get_question_locator(self, index):
        locator_type, locator_value = MainPageLocators.QUESTION_LOCATOR_TEMPLATE
        return (locator_type, locator_value.format(index))

    @allure.step('Получить локатор ответа по индексу {index}')
    def get_answer_locator(self, index):
        locator_type, locator_value = MainPageLocators.ANSWER_LOCATOR_TEMPLATE
        return (locator_type, locator_value.format(index))

    @allure.step('Кликнуть на логотип Самоката')
    def click_scooter_logo(self):
        self.click_element(MainPageLocators.SCOOTER_LOGO)

    @allure.step('Кликнуть на логотип Яндекса')
    def click_yandex_logo(self):
        self.click_element(MainPageLocators.YANDEX_LOGO)

    @allure.step('Кликнуть на кнопку "Заказать" в хедере')
    def click_order_button_header(self):
        self.click_element(MainPageLocators.ORDER_BUTTON_HEADER)

    @allure.step('Кликнуть на кнопку "Заказать" в футере')
    def click_order_button_footer(self):
        self.scroll_to_element(MainPageLocators.ORDER_BUTTON_FOOTER)
        self.click_element(MainPageLocators.ORDER_BUTTON_FOOTER)
