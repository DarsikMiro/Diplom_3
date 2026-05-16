import allure
from pages.base_page import BasePage
from locators.login_page_locators import LoginPageLocators


class LoginPage(BasePage):

    def __init__(self, driver, timeout=10):
        super().__init__(driver, timeout)
        self.locators = LoginPageLocators()

    @allure.step('Нажать на кнопку "Восстановить пароль"')
    def click_forgot_password_link(self):
        self.click_on_element(LoginPageLocators.FORGOT_PASSWORD_LINK)

    @allure.step("Ввести email на странице восстановления пароля")
    def enter_reset_email(self, email):
        self.fill_field(LoginPageLocators.RESET_PASSWORD_EMAIL, email)

    @allure.step('Нажать на кнопку "Восстановить"')
    def click_reset_button(self):
        self.click_on_element(LoginPageLocators.RESET_PASSWORD_BUTTON)

    @allure.step("Ввести новый пароль")
    def enter_new_password(self, password):
        self.fill_field(LoginPageLocators.NEW_PASSWORD_FIELD, password)

    @allure.step("Нажать на кнопку показать/скрыть пароль")
    def click_show_hide_password_button(self):
        self.click_on_element(LoginPageLocators.SHOW_HIDE_PASSWORD_BUTTON)

    @allure.step("Проверить, что поле пароля активно (подсвечено)")
    def is_password_field_active(self):
        active_element = self.wait_for_element_visible(
            LoginPageLocators.ACTIVE_PASSWORD_FIELD
        )
        return active_element.is_displayed()

    @allure.step("Проверить, что открыта страница восстановления пароля")
    def is_on_reset_password_page(self):
        current_url = self.get_current_url()
        return "/forgot-password" in current_url

    @allure.step("Проверить, что кнопка входа отображается")
    def is_login_button_displayed(self):
        return self.element_displayed(LoginPageLocators.LOGIN_BUTTON)
