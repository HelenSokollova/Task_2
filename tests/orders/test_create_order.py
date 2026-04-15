import pytest
from methods.order_methods import OrderMethods
import allure
import data

class TestCreateOrder:
    @allure.title('Проверка успешного создания заказа с корректным хешем хотя бы одного из переданных элементов без авторизации')
    @allure.description('Параметризованный тест. Проверяем, что заказ создан пользователем без авторизации с ингредиентами и без ингредиентов, с некорректным хешем ингредиента, с некорректным хешем булки, код ответа 200, структура ответа корректна')
    @pytest.mark.parametrize('order_data', data.order_data)
    def test_create_order_success_without_authorization(self, order_data):
        response_data, status_code = OrderMethods().create_order(order_data)
        assert status_code == 200
        assert response_data.get('order')

    @allure.title('Проверка неуспешного создания заказа с некорректными хешами всех переданных элементов без авторизации')
    @allure.description('Проверяем, что заказ не создан пользователем без авторизации с некорректными хешами всех переданных элементов, код ответа 400, сообщение об ошибке корректно')
    def test_create_order_with_incorrect_hashes_without_authorization(self):
        order_data = data.order_data_incorrect
        response_data, status_code = OrderMethods().create_order(order_data)
        assert status_code == 400
        assert response_data.get('message') == data.message_order_with_incorrect_hashes

    @allure.title('Проверка успешного создания заказа с корректным хешем хотя бы одного из переданных элементов с авторизацией')
    @allure.description('Параметризованный тест. Проверяем, что заказ создан пользователем с авторизацией с ингредиентами и без ингредиентов, с некорректным хешем ингредиента, с некорректным хешем булки, код ответа 200, структура ответа корректна')
    @pytest.mark.parametrize('order_data', data.order_data)
    def test_create_order_success_with_authorization(self, create_user_and_delete, order_data):
        token = create_user_and_delete
        headers = {"Authorization": token}
        response_data, status_code = OrderMethods().create_order(order_data, headers)
        assert status_code == 200
        assert response_data.get('order')

    @allure.title('Проверка неуспешного создания заказа с некорректными хешами всех переданных элементов c авторизацией')
    @allure.description('Проверяем, что заказ не создан пользователем с авторизацией с некорректными хешами всех переданных элементов, код ответа 400, сообщение об ошибке корректно')
    def test_create_order_with_incorrect_hashes_with_authorization(self, create_user_and_delete):
        order_data = data.order_data_incorrect
        token = create_user_and_delete
        headers = {"Authorization": token}
        response_data, status_code = OrderMethods().create_order(order_data, headers)
        assert status_code == 400
        assert response_data.get('message') == data.message_order_with_incorrect_hashes
