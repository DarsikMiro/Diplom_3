class Url:
    BASE_URL = 'https://stellarburgers.education-services.ru'

    FEED_URL = f'{BASE_URL}/feed'
    CREATE_USER = f'{BASE_URL}/api/auth/register'
    DELETE_USER = f'{BASE_URL}/api/auth/user'
    
    LOGIN_URL = f'{BASE_URL}/login'
    FORGOT_PASSWORD_URL = f'{BASE_URL}/forgot-password'
    RESET_PASSWORD_URL = f'{BASE_URL}/reset-password'