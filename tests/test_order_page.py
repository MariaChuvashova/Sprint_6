import pytest
import allure
from pages.main_page import MainPage
from pages.order_page import OrderPage
from data import Users
from urls import Urls

@pytest.mark.usefixtures('driver')
@allure.feature('Страница заказа')
class TestOrderPage:
    @allure.title('Оформление заказа через кнопку в хедере')
    def test_order_via_header_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button_header()
        urls = Urls()
        order_page.wait_for_url_contains('order')
        current_url = order_page.get_current_url()
        assert current_url == urls.ORDER_PAGE
        order_page.fill_first_order_form(Users.user_1)
        order_page.click_next_button()
        order_page.fill_second_order_form(Users.user_1)
        order_page.click_order_button()
        order_page.confirm_order()
        assert order_page.check_success_message()

    @allure.title('Оформление заказа через кнопку в футере')
    def test_order_via_footer_button(self, driver):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)
        main_page.accept_cookies()
        main_page.click_order_button_footer()
        urls = Urls()
        order_page.wait_for_url_contains('order')
        current_url = order_page.get_current_url()
        assert current_url == urls.ORDER_PAGE
        order_page.fill_first_order_form(Users.user_2)
        order_page.click_next_button()
        order_page.fill_second_order_form(Users.user_2)
        order_page.click_order_button()
        order_page.confirm_order()
        assert order_page.check_success_message()
