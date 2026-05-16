from selenium.webdriver.common.by import By


class BasePageLocators:
    #Главная страница кнопка и поля
    LOGIN_BUTTON_MAIN = (By.XPATH, "//button[contains(., 'Войти в аккаунт')]")
    EMAIL_FIELD = (By.XPATH, "//input[@type='text']")
    PASS_FIELD = (By.XPATH, "//input[@type='password']")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(., 'Войти')]")

    #Конструктор и лента заказов
    CONSTRUCTOR_BUTTON = (By.XPATH, "//p[text()='Конструктор']")
    ORDER_FEED_BUTTON = (By.XPATH, "//p[text()='Лента Заказов']")
    BURGER_CONSTRUCTOR = (By.XPATH, "//ul[contains(@class, 'BurgerConstructor_basket__list__l9dp_')]")
    TITLE_FEED = (By.XPATH, "//h1[@class='text text_type_main-large mt-10 mb-5' and text()='Лента заказов']")

    #Ингредиенты: булочка и соус
    FLUOR_BUN = (By.XPATH, '//img[@alt="Флюоресцентная булка R2-D3"]')
    INGREDIENT_BUN = (By.XPATH, "//img[contains(@alt, 'Флюоресцентная булка R2-D3')]")
    INGREDIENT_SOUCE = (By.XPATH, "//img[contains(@alt, 'Соус Spicy-X')]")

    #Всплывающее окно и счетчик
    INGREDIENT_COUNTER = (By.XPATH, "//p[text()='Соус Spicy-X']/ancestor::a//p[contains(@class, 'counter_counter__num')]")
    MODAL = (By.XPATH, "//div[contains(@class, 'Modal_modal')]")
    MODAL_CLOSE = (By.XPATH, '//button[contains(@class, "Modal_modal__close")]')
    
    #Личный кабинет
    PERSONAL_ACCOUNT_BUTTON = (By.XPATH, "//p[text()='Личный Кабинет']")
    ORDER_HISTORY_BUTTON = (By.XPATH, "//a[contains(@href, '/account/order-history')]")
    LOGOUT_BUTTON = (By.XPATH, "//button[text()='Выход']")
    ORDER_HISTORY_TITLE = (By.XPATH, "//h1[text()='История заказов']")