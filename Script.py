import requests
import bs4
from pprint import pprint

# Условие задачи и добавление новых списков:

KEYWORDS = ['дизайн', 'фото', 'web', 'python']
cleaned_article_text = ''
parsed_data = []

# Получение страницы

response = requests.get('https://habr.com/ru/articles/')
response.raise_for_status()
soup = bs4.BeautifulSoup(response.text, features='lxml')

# Нахождение нужной нам информации через BeautifulSoup

articles_block = soup.select_one('div.tm-articles-list')
articles_list = articles_block.select('article.tm-articles-list__item')

# Цикл перебора статей для нахождения ссылок
for article in articles_list:
    link = 'https://habr.com' + article.select_one('a.tm-title__link')['href']

    # Нахождение title, date для каждой ссылки

    response = requests.get(link)
    response.raise_for_status()
    articles_soup = bs4.BeautifulSoup(response.text, features='lxml')
    title = articles_soup.select_one("h1").text.strip()
    article_text = articles_soup.select_one("div.article-formatted-body")
    date = articles_soup.select_one('time')['datetime']
    article_full_text = articles_soup.select_one("p")

    # Цикл перебора всего текста статьи целиком (доп.задание)

    for p in article_full_text:
        cleaned_article_text += p.get_text() + ' '
    cleaned_article_text = cleaned_article_text.lower()

    # Нахождение нужных статей по условию и запись в parsed_data

    for word in KEYWORDS:
        if word in cleaned_article_text:
            parsed_data.append({

                'date': date,
                'title': title,
                'link': link,

            })

# Вывод результата по условию задачи
pprint(parsed_data)
