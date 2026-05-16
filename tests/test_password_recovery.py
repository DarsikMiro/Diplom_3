import allure
from pages.login_page import LoginPage
from helpers.urls import Url
from helpers.data_faker import generate_user


@allure.feature("Восстановление пароля")
class TestPasswordRecovery:

    @allure.title("Проверка перехода на страницу восстановления пароля")
    def test_forgot_password_link_redirect(self, browser):
        login_page = LoginPage(browser)
        login_page.open_page(Url.LOGIN_URL)

        login_page.click_forgot_password_link()

        assert (
            login_page.is_on_reset_password_page()
        ), "Страница восстановления пароля не открылась"

    @allure.title("Проверка восстановления пароля с валидным email")
    def test_password_recovery_with_valid_email(self, browser):
        user_data = generate_user()
        login_page = LoginPage(browser)
        login_page.open_page(Url.FORGOT_PASSWORD_URL)

        login_page.enter_reset_email(user_data["email"])
        login_page.click_reset_button()

        login_page.wait_for_page_load(Url.RESET_PASSWORD_URL)

        assert (
            login_page.get_current_url() == Url.RESET_PASSWORD_URL
        ), "Редирект на страницу сброса пароля не выполнен"

    @allure.title("Проверка подсветки поля пароля при клике на кнопку показать/скрыть")
    def test_show_hide_password_button_highlights_field(self, browser):
        new_password = "NewPass123!"
        login_page = LoginPage(browser)
        login_page.open_page(Url.LOGIN_URL)
        login_page.click_forgot_password_link()
        login_page.enter_reset_email("test@example.com")
        login_page.click_reset_button()

        login_page.enter_new_password(new_password)

        login_page.click_show_hide_password_button()

        assert login_page.is_password_field_active(), "Поле пароля не подсвечено"
