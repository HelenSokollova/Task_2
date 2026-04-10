import pytest
from methods.user_methods import UserMethods
import allure
import data

class TestCreateUser:
    @allure.title('Проверка успешного создания пользователя')
    @allure.description('Проверяем, что пользователь создан, код ответа 200, структура ответа корректна')
    def test_create_user_success(self, delete_user):
        response_data, status_code = UserMethods().create_user()
        assert status_code == 200
        assert response_data.get('accessToken')
        delete_user[0] = response_data['accessToken']

    @allure.title('Проверка неуспешного создания пользователя с существующим email')
    @allure.description('Проверяем, что при создании пользователя с уже существующим email код ответа 403, сообщение об ошибке корректно')
    def test_register_existing_user(self):
        user_data = data.existing_user
        response_data, status_code = UserMethods().create_user(user_data)
        assert status_code == 403
        assert response_data.get('message') == data.message_user_exists
        
    @allure.title('Проверка неуспешного создания пользователя без email, пароля или имени')
    @allure.description('Параметризованный тест. Проверяем невозможность создания пользователя без email, пароля или имени, код ответа 403, сообщение об ошибке корректно')
    @pytest.mark.parametrize('user_data', data.email_pass_name_uncorrect)
    def test_without_a_required_field(self, user_data):
        response_data, status_code = UserMethods().create_user(user_data)
        assert status_code == 403
        assert response_data.get("message") == data.message_without_a_required_field

