from newsapi import NewsApiClient
from kafka_consumer import send_news
from database import get_all_companies
from dotenv import load_dotenv
import yfinance as yf
import feedparser
import os
import time

load_dotenv()

newsapi = NewsApiClient(api_key=os.environ.get('NEWS_API_KEY'))

TICKER_MAP = {
    'apple': 'AAPL',
    'tesla': 'TSLA',
    'walmart': 'WMT',
    'amazon': 'AMZN',
    'google': 'GOOGL',
    'microsoft': 'MSFT',
    'nike': 'NKE',
    'samsung': 'SSNLF',
    'boeing': 'BA',
    'ford': 'F',
    'toyota': 'TM',
    'meta': 'META',
    'netflix': 'NFLX',
    'nvidia': 'NVDA',
    'coca cola': 'KO',
    'pepsi': 'PEP',
    'johnson & johnson': 'JNJ',
    'exxon': 'XOM',
    'mcdonalds': 'MCD',
    'starbucks': 'SBUX'
}


def get_ticker(company: str):
    return TICKER_MAP.get(company.lower(), company.upper())


def fetch_google_news(company: str):
    print(f"Fetching Google News for {company}...")
    try:
        import requests
        import xml.etree.ElementTree as ET

        url = f"https://news.google.com/rss/search?q={company}&hl=en-US&gl=US&ceid=US:en"
        r = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})

        root = ET.fromstring(r.text)
        items = root.findall('./channel/item')

        if items:
            for item in items[:5]:
                headline = item.find('title').text
                source = 'Google News'
                print(f"Found (Google): {headline}")
                send_news(company, headline, source)
        else:
            print(f"No Google News found for {company}")
    except Exception as e:
        print(f"Google News error for {company}: {e}")


def fetch_yahoo_news(company: str):
    ticker_symbol = get_ticker(company)
    print(f"Fetching Yahoo Finance news for {company} ({ticker_symbol})...")
    try:
        ticker = yf.Ticker(ticker_symbol)
        news = ticker.news

        if news:
            for article in news[:5]:
                headline = article.get('title', '')
                source = 'Yahoo Finance'
                if headline:
                    print(f"Found (Yahoo): {headline}")
                    send_news(company, headline, source)
        else:
            print(f"No Yahoo Finance news found for {company}")
    except Exception as e:
        print(f"Yahoo Finance error for {company}: {e}")


def fetch_newsapi_news(company: str):
    print(f"Fetching NewsAPI news for {company}...")
    try:
        articles = newsapi.get_everything(
            q=f"{company}",
            language='en',
            sort_by='publishedAt',
            page_size=10
        )
        if articles['status'] == 'ok':
            for article in articles['articles']:
                headline = article['title']
                source = article['source']['name']
                print(f"Found (NewsAPI): {headline}")
                send_news(company, headline, source)
    except Exception as e:
        print(f"NewsAPI error for {company}: {e}")


def fetch_all_companies():
    companies = get_all_companies()
    if not companies:
        print("No companies being monitored yet!")
        return

    for company in companies:
        fetch_newsapi_news(company)
        fetch_yahoo_news(company)
        fetch_google_news(company)
        time.sleep(1)


def start_news_fetcher():
    print("Starting news fetcher...")
    while True:
        fetch_all_companies()
        print("Waiting 30 minutes before next fetch...")
        time.sleep(1800)


if __name__ == '__main__':
    start_news_fetcher()
