"""Marhala 2: pichle 24 ghante ki news jama karna."""
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime

SOURCES = {
    "TechCrunch": "https://techcrunch.com/feed/",
    "Dawn Business": "https://www.dawn.com/feeds/business",
    "CNBC": "https://www.cnbc.com/id/10001147/device/rss/rss.html",
}


def download(url):
    request = urllib.request.Request(url, headers={"User-Agent": "SubahNews/1.0"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def parse_feed(xml_data, source, since):
    news = []
    for item in ET.fromstring(xml_data).iter("item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        date_text = (item.findtext("pubDate") or "").strip()
        if not (title and link and date_text):
            continue
        try:
            published = parsedate_to_datetime(date_text)
        except (TypeError, ValueError):
            continue
        if published.tzinfo is None:
            published = published.replace(tzinfo=timezone.utc)
        if published >= since:
                        text = (item.findtext("description") or "").strip()
            news.append({"source": source, "title": title, "link": link, "text": text})
    return news


def main():
    since = datetime.now(timezone.utc) - timedelta(hours=24)
    total = 0
    for source, url in SOURCES.items():
        try:
            news = parse_feed(download(url), source, since)
        except Exception as error:
            print(f"\nWARNING: {source} se news nahi aayi: {error}")
            continue
        total += len(news)
        print(f"\n== {source}: {len(news)} news ==")
        for item in news[:5]:
            print(f"- {item['title']}\n  {item['link']}")
    print(f"\nKul news: {total}")
    if total == 0:
        raise SystemExit("Koi news nahi mili")


if __name__ == "__main__":
    main()
