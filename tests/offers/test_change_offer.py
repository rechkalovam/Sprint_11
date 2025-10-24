import allure
from methods.offer_methods import OfferMethods
from data import OFFER_CHANGE_DATA, OFFER_IMAGE
from payloads import CHANGE_OFFER_OTHER_USER_ERROR_BODY


@allure.feature("Изменение объявления")
class TestChangeOffer:

    @allure.title("Успешное изменение объявления")
    def test_change_offer_success(self, create_offer):
        id, token = create_offer
        status, message = OfferMethods().change_offer(token, id, OFFER_CHANGE_DATA, OFFER_IMAGE)
        assert status == 200 and message["id"] is not None, f'Полученный код ответа: {status}, тело ответа: {message}'

    @allure.title("Попытка изменения объявления, созданного другим пользователем")
    def test_change_offer_other_user_error(self, create_offer, create_and_login_second_user):
        id = create_offer[0]
        token = create_and_login_second_user
        status, message = OfferMethods().change_offer(token, id, OFFER_CHANGE_DATA, OFFER_IMAGE)
        assert status == 401 and message == CHANGE_OFFER_OTHER_USER_ERROR_BODY, f'Полученный код ответа: {status}, тело ответа: {message}'