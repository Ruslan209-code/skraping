import requests
from bs4 import BeautifulSoup


def get_nbu_exchange_rates():
    url = "https://bank.gov.ua/ua/markets/exchangerates"

    response = requests.get(url)

    if response.status_code != 200:
        print("Помилка під час отримання даних. Перевірте з'єднання.")
        return

    soup = BeautifulSoup(response.text, 'html.parser')

    table = soup.find('table')

    if not table:
        print("Не вдалося знайти таблицю на сторінці.")
        return

    tbody = table.find('tbody')
    rows = tbody.find_all('tr')


    header = f"| {'Код цифровий':^14} | {'Код літерний':^14} | {'Назва валюти':^30} | {'Офіційний курс':^16} |"
    print(header)
    print("-" * len(header))

    for row in rows:
        cols = row.find_all('td')

        if len(cols) >= 5:
            digital_code = cols[0].text.strip()
            letter_code = cols[1].text.strip()
            currency_name = cols[3].text.strip()
            rate = cols[4].text.strip()

            print(f"| {digital_code:^14} | {letter_code:^14} | {currency_name:<30} | {rate:>16} |")


if __name__ == "__main__":
    get_nbu_exchange_rates()