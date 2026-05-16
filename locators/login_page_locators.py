from selenium.webdriver.common.by import By


class LoginPageLocators:
    # Кнопка "Восстановить пароль"
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[text()='Восстановить пароль']")

    # Страница восстановления пароля
    RESET_PASSWORD_EMAIL = (
        By.XPATH,
        "//label[text()='Email']/following-sibling::input",
    )
    RESET_PASSWORD_BUTTON = (By.XPATH, "//button[text()='Восстановить']")

    # Поле для ввода нового пароля (после восстановления)
    NEW_PASSWORD_FIELD = (By.XPATH, "//label[text()='Пароль']/following-sibling::input")
    # Кнопка показать/скрыть пароль
    SHOW_HIDE_PASSWORD_BUTTON = (By.XPATH, "//div[contains(@class, 'input__icon')]")
    # Активное/подсвеченное поле пароля
    ACTIVE_PASSWORD_FIELD = (
        By.XPATH,
        "//div[contains(@class, 'input_status_active')]//input",
    )

    # Поле email на странице логина
    LOGIN_EMAIL_FIELD = (By.XPATH, "//label[text()='Email']/following-sibling::input")
    LOGIN_PASSWORD_FIELD = (
        By.XPATH,
        "//label[text()='Пароль']/following-sibling::input",
    )
    LOGIN_BUTTON = (By.XPATH, "//button[text()='Войти']")
