import requests # Дополнительные библиотеки
import json # Библиотека JSON
from config import API_TOKEN, API_KEY

class APIException(Exception): # Исключение APIException
    pass


class CurrencyConverter: # Дополнительные структуры данных (класс или функция)
    @staticmethod
    def get_price(base: str, quote: str, amount: str) -> float:
        """Получает цену одной валюты в другой.

        Args:
            base: Валюта, цену которой нужно узнать.
            quote: Валюта, в которой нужно узнать цену.
            amount: Количество первой валюты.

        Returns:
            Цена в валюте quote.

        Raises:
            APIException: Если валюта не найдена или введены некорректные данные.
        """
        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/USD"
        response = requests.get(url) # костыль
        response.raise_for_status()  # Проверка на ошибки HTTP
        data = json.loads(response.text)
        rates_k = list(data['conversion_rates'].keys())
        try:
            if base not in rates_k:
                raise APIException(f"Валюта '{base}' не найдена.")
        except requests.exceptions.RequestException as e:
            raise APIException(f"Ошибка при запросе к API: {e}") # конец костыля


        url = f"https://v6.exchangerate-api.com/v6/{API_KEY}/latest/{base}" # Запросы к стороннему API

        try:
            response = requests.get(url)
            response.raise_for_status()  # Проверка на ошибки HTTP
            data = json.loads(response.text)
            print(data)
            rates_k = list(data['conversion_rates'].keys())
            if quote not in rates_k:
                raise APIException(f"Валюта '{quote}' не найдена.")
            try:
                amount_float = float(amount)
            except ValueError:
                raise APIException(f"Некорректное количество: '{amount}'. Введите число.")

            rate = data['conversion_rates'][quote]
            total_price = amount_float * rate
            return total_price

        except requests.exceptions.RequestException as e:
            raise APIException(f"Ошибка при запросе к API: {e}")
        except Exception as e:
            # Обработка других непредвиденных ошибок
            raise APIException(f"Произошла непредвиденная ошибка: {e}")


