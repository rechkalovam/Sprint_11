import requests
import allure
from requests.exceptions import JSONDecodeError
from urls import BASE_URL, OFFER_CREATE_URL, OFFER_CHANGE_DATA_URL, OFFER_DELETE_URL


class OfferMethods:

    @allure.step("Создание объявления")
    def create_offer(self, token, data, files):
        response = requests.post(f'{BASE_URL}{OFFER_CREATE_URL}', headers = {'Authorization': f'Bearer {token}'}, data=data, files=files)
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Изменение объявления")
    def change_offer(self, token, id, data, files):
        response = requests.patch(f'{BASE_URL}{OFFER_CHANGE_DATA_URL}/{id}', headers = {'Authorization': f'Bearer {token}'}, data=data, files=files)
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text

    @allure.step("Удаление объявления")
    def delete_offer(self, token, id):
        response = requests.delete(f'{BASE_URL}{OFFER_DELETE_URL}/{id}', headers = {'Authorization': f'Bearer {token}'})
        try:
            return response.status_code, response.json()
        except JSONDecodeError:
            return response.status_code, response.text