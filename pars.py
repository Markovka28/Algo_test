import requests
from bs4 import BeautifulSoup

# 1. Загружаем страницу
url = "https://algoritmika96.ru"  # пример сайта
response = requests.get(url)

if response.status_code == 200:
    # 2. Парсим HTML
    soup = BeautifulSoup(response.text, "html.parser")

    # 3. Пример: вытащим все заголовки <h1>
    h1_list = soup.find_all("h1")
    for h1 in h1_list:
        print(h1.text.strip())

else:
    print("Не удалось загрузить страницу")