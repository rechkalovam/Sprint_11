import allure
from methods.offer_methods import OfferMethods
from data import OFFER_DATA, OFFER_IMAGE


@allure.feature("Создание объявления")
class TestCreateOffer:

    @allure.step("Успешное создание объявления")
    def test_create_offer_success(self, login_user):
        status, message = OfferMethods().create_offer(login_user, OFFER_DATA, OFFER_IMAGE)
        assert status == 201 and message["id"] is not None, f'Полученный код ответа: {status}, тело ответа: {message}'
