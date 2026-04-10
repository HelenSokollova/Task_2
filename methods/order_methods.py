import requests
from urls import Urls
import json
import allure

class OrderMethods:
    @allure.step("Создать заказ")
    def create_order(self, params=None, headers=None):
        response = requests.post(f'{Urls.BASE_URL}{Urls.ORDERS_URL}', json=params, headers=headers)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code

    @allure.step("Поучить список заказов")   
    def get_order_list_of_user(self, headers=None):
        response = requests.get(f'{Urls.BASE_URL}{Urls.ORDERS_URL}', headers=headers)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        