import requests
from urls import Urls
import json
import allure
from helpers import generate_random_string

class UserMethods:
    @allure.step("Создать пользователя")
    def create_user(self, params=None):
        if params is None:
            params = self.generate_user_data()
        response = requests.post(f'{Urls.BASE_URL}{Urls.USERS_URL}register', json=params)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        
    @allure.step("Залогинить пользователя")
    def login_user(self, params):
        response = requests.post(f'{Urls.BASE_URL}{Urls.USERS_URL}login', json=params)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        
    @allure.step("Изменить данные пользователя")
    def update_user(self, params, token=None):
        headers = {}
        if token:
            headers = {'Authorization': token, 'Content-Type': 'application/json'}
        response = requests.patch(f'{Urls.BASE_URL}{Urls.USERS_URL}user', json=params, headers=headers)
        try:
            return response.json(), response.status_code
        except json.decoder.JSONDecodeError:
            return response.text, response.status_code
        

    @staticmethod
    def generate_user_data():
        data = {
        "email": f'{generate_random_string(10)}@gmail.com',
        "password": generate_random_string(10),
        "name": generate_random_string(10)
        }
        return data
    