import yfinance as yf
import requests
import time
from bs4 import BeautifulSoup

def def_n_articles(query: str, n: int):
    search_results = yf.Search(query, news_count=n).news
    articles_content_metadata = []

    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36"
    }

    session = requests.Session()
    session.headers.update(headers)

    for item in search_results:
        article_link = item.get('link')
        if not article_link:
            continue

        print(f"\nDownloading: {item.get('title')}")

        try:
            response = session.get(article_link, timeout=10)
            soup = BeautifulSoup(response.text, 'html.parser')

            content_div = soup.find('div', attrs={'data-testid': 'article-body'})

            if content_div:
                paragraphs = content_div.find_all('p')
                text_list = [p.get_text(strip=True) for p in paragraphs]
                article_text = '\n'.join(text_list)

                artykul_dict = {
                    'title': item.get('title', ''),
                    'ticker': item.get('relatedTickers', ''),
                    'link': article_link,
                    'content': article_text
                }
                
                articles_content_metadata.append(artykul_dict)
                print(f" -> Num of paragraphs: {len(paragraphs)}")
            else:
                print(f"Didn't find div 'content_div")
                
        except Exception as e:
            print(f"HTTP connection error: {e}")

    return articles_content_metadata
