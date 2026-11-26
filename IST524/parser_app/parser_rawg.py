
import requests
from bs4 import BeautifulSoup as Bs
from urllib.parse import urljoin

URL = 'https://itch.io/games/top-rated'

HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120.0.0.0 Safari/537.36'
}


def get_html(url, params=None):
    response = requests.get(
        url,
        headers=HEADERS,
        params=params,
        timeout=30
    )
    response.raise_for_status()
    return response


def get_data(html):
    bs = Bs(html, 'html.parser')

    items = bs.select('.game_cell')

    rawg_list = []

    for item in items:

        title_tag = item.select_one('.game_title a')

        image_tag = item.select_one('.game_thumb img')

        if not title_tag:
            continue

        title = title_tag.get_text(strip=True)

        image = ''

        if image_tag:
            image = (
                image_tag.get('data-lazy_src')
                or image_tag.get('data-src')
                or image_tag.get('src')
                or ''
            )

            if image:
                image = urljoin(URL, image)

        if title:
            rawg_list.append({
                'title': title,
                'image': image
            })

    return rawg_list


def parsing_rawg():
    all_games = []

    for page in range(1, 3):

        response = get_html(
            URL,
            params={'page': page}
        )

        games = get_data(response.text)

        print(f'Страница {page}: найдено {len(games)} игр')

        all_games.extend(games)

    return all_games
