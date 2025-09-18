import telebot # Дополнительные библиотеки
from config import API_TOKEN, API_KEY
from extencions import *  # Хранение в файле extensions.py


bot = telebot.TeleBot(API_TOKEN)


@bot.message_handler(commands=['start', 'help'])
def send_welcome(message):
    instructions = (
        "Привет! Я бот-конвертер валют.\n"
        "Для конвертации введите сообщение в формате:\n"
        "<имя валюты, цену которой хотите узнать> <имя валюты, в которой узнать цену> <количество>\n"
        "Например: \"USD RUB 10\"\n"
        "\nДоступные команды:\n"
        "/start, /help - показать инструкции\n"
        "/values - показать список доступных валют"
    )
    bot.reply_to(message, instructions)


@bot.message_handler(commands=['values']) # Ввод команды /values
def send_values(message):
    available_currencies = (
        "Доступные валюты:\n"
        "- EUR (Евро)\n"
        "- USD (Доллар США)\n"
        "- RUB (Российский рубль)\n"
        "- GBP (Британский фунт)\n"
        "- JPY (Японская йена)\n"
        "- CNY (Китайский юань)\n"
        "... и многие другие!"
    )
    bot.reply_to(message, available_currencies)


@bot.message_handler(content_types=['text'])
def handle_text(message):
    try:
        values = message.text.split(' ')

        if len(values) != 3:
            raise APIException("Неверный формат ввода. Пожалуйста, следуйте инструкциям.")

        base_currency, quote_currency, amount_str = values

        # Проверка на совпадение валют
        if base_currency == quote_currency:
            raise APIException("Базовая и целевая валюты не должны совпадать.")

        # Возврат цены валюты при отправке сообщения пользователем
        converted_amount = CurrencyConverter.get_price(base_currency, quote_currency, amount_str)

        response_text = f"{amount_str} {base_currency.upper()} = {converted_amount:.2f} {quote_currency.upper()}"
        bot.reply_to(message, response_text)

    except APIException as e:
        bot.reply_to(message, f"Ошибка: {e}")
    except Exception as e:
        # Обработка непредвиденных ошибок, которые не были пойманы в get_price
        bot.reply_to(message, f"Произошла непредвиденная ошибка: {e}")


if __name__ == '__main__':
    bot.polling(none_stop=True)
