import pytest
from methods.user_methods import UserMethods
import allure
import data

class TestUpdateUser:

    @allure.title('Проверка успешного изменения данных пользователя с авторизацией')
    @allure.description('Параметризованный тест. Проверяем возможность изменить данные пользователя с авторизацией, код ответа 200, структура ответа корректна')
    @pytest.mark.parametrize('user_data', data.email_pass_update)
    def test_update_user_data_with_authorization(self, create_user_and_delete, user_data):
        token = create_user_and_delete
        response_data, status_code = UserMethods().update_user(user_data, token)
        assert status_code == 200
        assert response_data.get('user')


    @allure.title('Проверка неуспешного изменения данных пользователя без авторизации')
    @allure.description('Параметризованный тест. Проверяем невозможность изменить данные пользователя без авторизации, код ответа 401, сообщение об ошибке корректно')
    @pytest.mark.parametrize('user_data', data.email_pass_update)
    def test_update_user_data_without_authorization(self, user_data):
        response_data, status_code = UserMethods().update_user(user_data)
        assert status_code == 401
        assert response_data.get("message") == data.message_update_user_without_authorization
