import allure
from methods.offer_methods import OfferMethods
from payloads import DELETE_OFFER_SUCCESS_BODY


@allure.feature("Удаление объявления")
class TestDeleteOffer:

    @allure.title("Успешное удаление объявления")
    def test_delete_offer_success(self, create_offer):
        id, token = create_offer
        status, message = OfferMethods().delete_offer(token, id)
        assert status == 200 and message == DELETE_OFFER_SUCCESS_BODY, f'Полученный код ответа: {status}, тело ответа: {message}'