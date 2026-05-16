import allure
from pages.account_page import AccountPage


@allure.feature('Личный кабинет')
class TestPersonalAccount:
    
    @allure.title('Переход в личный кабинет по клику на кнопку "Личный кабинет"')
    def test_go_to_personal_account(self, logged_in_browser):
        account_page = AccountPage(logged_in_browser)
        
        account_page.click_personal_account()
        
        assert account_page.is_on_account_page(), "Страница личного кабинета не открылась"
    
    @allure.title('Переход в раздел "История заказов" из личного кабинета')
    def test_go_to_order_history(self, logged_in_browser):
        account_page = AccountPage(logged_in_browser)

        account_page.click_personal_account()

        account_page.click_order_history()

        assert account_page.is_on_order_history_page(), "Страница истории заказов не открылась"
    
    @allure.title('Выход из аккаунта через личный кабинет')
    def test_logout_from_account(self, logged_in_browser):
        account_page = AccountPage(logged_in_browser)

        account_page.click_personal_account()

        account_page.click_logout()

        account_page.wait_for_logout_redirect()

        assert account_page.is_logged_out(), "Пользователь не был перенаправлен на страницу логина"