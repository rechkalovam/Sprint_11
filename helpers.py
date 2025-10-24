import random
import string


class HelpersMethods:

    @staticmethod
    def generate_user_data():
        email = ''.join(random.choices(string.ascii_lowercase + string.digits, k=8)) + '@example.ru'
        password = ''.join(random.choice(string.digits) for _ in range(random.randint(4, 8)))
        return {
            "email": email,
            "password": password
        }