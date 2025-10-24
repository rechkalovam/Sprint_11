import pytest
from methods.offer_methods import OfferMethods
from helpers import HelpersMethods
from data import OFFER_DATA, OFFER_IMAGE
from methods.user_methods import UserMethods


@pytest.fixture()
def register_user():
    data = {
        "email": HelpersMethods.generate_user_data()["email"],
        "password": HelpersMethods.generate_user_data()["password"],
        "submitPassword": HelpersMethods.generate_user_data()["password"]
    }
    UserMethods().register_user(data)
    return {"email": data["email"], "password": data["password"]}

@pytest.fixture()
def login_user(register_user):
    response = UserMethods().login_user(register_user)
    token = response[1]['token']['access_token']
    return token

@pytest.fixture()
def create_and_login_second_user():
    data = {
        "email": HelpersMethods.generate_user_data()["email"],
        "password": HelpersMethods.generate_user_data()["password"],
        "submitPassword": HelpersMethods.generate_user_data()["password"]
    }
    UserMethods().register_user(data)
    response = UserMethods().login_user({"email": data["email"], "password": data["password"]})
    token = response[1]['token']['access_token']
    return token


@pytest.fixture()
def create_offer(login_user):
    token = login_user
    response = OfferMethods().create_offer(token, OFFER_DATA, OFFER_IMAGE)
    return response[1]['id'], token
