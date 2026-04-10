import pytest
from methods.user_methods import UserMethods
import allure
import data

class TestLoginUser:
    @allure.title('Проверка успешного логина зарегистрированного пользователя')
    @allure.description('Проверяем, что при логине зарегистрированного пользователя код ответа 200, структура ответа корректна')
    def test_login_existing_user(self):
        user_data = data.existing_user
        response_data, status_code = UserMethods().login_user(user_data)
        assert status_code == 200
        assert response_data.get('accessToken')

    @allure.title('Проверка неуспешного логина пользователя с некорректным email или паролем')
    @allure.description('Параметризованный тест. Проверяем невозможность логина пользователя с некорректным email или паролем, код ответа 401, сообщение об ошибке корректно')
    @pytest.mark.parametrize('user_data', data.email_pass_uncorrect)
    def test_login_user_with_incorrect_data(self, user_data):
        response_data, status_code = UserMethods().login_user(user_data)
        assert status_code == 401
        assert response_data.get("message") == data.message_login_user_with_incorrect_data
