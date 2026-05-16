import allure
from pages.base_page import BasePage
from locators.base_page_locators import BasePageLocators


class AccountPage(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.locators = BasePageLocators()

    @allure.step('Кликнуть на "Личный кабинет"')
    def click_personal_account(self):
        self.click_on_element(self.locators.PERSONAL_ACCOUNT_BUTTON)

    @allure.step('Кликнуть на "История заказов"')
    def click_order_history(self):
        self.click_on_element(self.locators.ORDER_HISTORY_BUTTON)

    @allure.step('Кликнуть на "Выход"')
    def click_logout(self):
        self.click_on_element(self.locators.LOGOUT_BUTTON)

    @allure.step("Проверить, что открыта страница истории заказов")
    def is_on_order_history_page(self):
        return "/account/order-history" in self.get_current_url()

    @allure.step("Проверить, что открыта страница личного кабинета")
    def is_on_account_page(self):
        return "/account" in self.get_current_url()

    @allure.step("Проверить, что пользователь вышел из аккаунта")
    def is_logged_out(self):
        return "/login" in self.get_current_url()

    @allure.step("Дождаться закрытия страницы личного кабинета после выхода")
    def wait_for_logout_redirect(self, timeout=10):
        from selenium.webdriver.support import expected_conditions as EC

        self.wait.until(EC.url_contains("/login"))
