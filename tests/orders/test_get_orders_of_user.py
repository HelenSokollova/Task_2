from methods.order_methods import OrderMethods
import allure
import data

class TestGetOrdersOfUser:
    @allure.title('Проверка невозможности получения заказов без авторизации пользователя')
    @allure.description('Проверяем, что список заказов пользователя без авторизации получить невозможно, код ответа 401, сообщение об ошибке корректно')
    def test_get_order_list_without_authorization(self):
        response_data, status_code = OrderMethods().get_order_list_of_user()
        assert status_code == 401
        assert response_data.get('message') == data.message_get_order_list_without_authorization

    @allure.title('Проверка успешного получения заказов авторизованным пользователем')
    @allure.description('Проверяем, что список заказов авторизованного пользователя получен успешно, код ответа 200, структура ответа корректна')
    def test_get_order_list_with_authorization_success(self, create_user_and_delete):
        token = create_user_and_delete
        headers = {"Authorization": token}
        create_response, _ = OrderMethods().create_order(data.order, headers)
        created_order_id = create_response.get('order', {}).get('_id')
        response_data, status_code = OrderMethods().get_order_list_of_user(headers=headers)
        assert status_code == 200
        assert response_data.get('orders', [])[0].get('_id') == created_order_id
