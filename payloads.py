#responses
REGISTER_USER_TWICE_ERROR_BODY = {"statusCode":400,"message":"Почта уже используется"}
CHANGE_OFFER_OTHER_USER_ERROR_BODY = {'message': 'Оффер не найден или у вас нет прав на его редактирование', 'error': 'Unauthorized', 'statusCode': 401}
DELETE_OFFER_SUCCESS_BODY = {'message': 'Объявление удалено успешно'}