import pytest
import requests
from helpers import generate_random_string
from urls import Urls
import data

@pytest.fixture(scope='function')
def delete_user():
    token = [None]
    yield token

    if token[0]:
        headers = {'Authorization': token[0], 'Content-Type': 'application/json'}
        requests.delete(f'{Urls.BASE_URL}{Urls.USERS_URL}user', headers=headers)


@pytest.fixture(scope='function')
def create_user_and_delete():
    user_email = f'{generate_random_string(10)}@gmail.com'
    user_password = generate_random_string(10)
    user_name = generate_random_string(10)
    
    user_data = {
        "email": user_email,
        "password": user_password,
        "name": user_name
    }
    
    user_create = requests.post(f'{Urls.BASE_URL}{Urls.USERS_URL}register', json=user_data)
    token = None
    if user_create.status_code == 200:
        token = user_create.json().get('accessToken')
    
    yield token  

    if token:
        headers = {'Authorization': token, 'Content-Type': 'application/json'}
        requests.delete(f'{Urls.BASE_URL}{Urls.USERS_URL}user', headers=headers)


