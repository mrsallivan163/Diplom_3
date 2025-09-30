import requests
from faker import Faker
from config import API, Url

class Helper:

    @staticmethod
    def create_user_data():
        fake = Faker()
        user_data = {
            "email": fake.email(),
            "password": fake.password(),
            "name": fake.name()}
        return user_data

    @staticmethod
    def register_new_user_and_return_credentials():
        payload = Helper.create_user_data()
        r = requests.post(f'{Url.MAIN}{API.CREATE_USER}', payload)
        data = r.json()
        return {
            'email': data['user']['email'],
            'password': payload['password'],
            'name': data['user']['name'],
            'auth_token': data['accessToken']
        }

    @staticmethod
    def delete_user_by_auth_token(auth_token):
        requests.delete(f'{Url.MAIN}{API.DELETE_USER}', headers={'Authorization': f'{auth_token}'})