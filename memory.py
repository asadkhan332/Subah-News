"""Marhala 3: dekhi hui news dobara na aaye."""
import json
from datetime import date, timedelta
from pathlib import Path

from fetch_news import SOURCES, download, parse_feed, datetime, timezone

MEMORY_FILE = Path("sent.json")
KEEP_DAYS = 30


def load_memory():
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text())
    return {}


def only_new(news, memory):
    fresh, links = [], set()
    for item in news:
        if item["link"] not in memory and item["link"] not in links:
            fresh.append(item)
            links.add(item["link"])
    return fresh


def remember(news, memory, today):
    for item in news:
        memory[item["link"]] = today.isoformat()
    oldest = (today - timedelta(days=KEEP_DAYS)).isoformat()
    return {link: day for link, day in memory.items() if day >= oldest}


def collect():
    since = datetime.now(timezone.utc) - timedelta(hours=24)
    news = []
    for source, url in SOURCES.items():
        try:
            news += parse_feed(download(url), source, since)
        except Exception as error:
            print(f"WARNING: {source} se news nahi aayi: {error}")
    return news


def main():
    memory = load_memory()
    news = collect()
    if not news:
        raise SystemExit("Koi news nahi mili")
    fresh = only_new(news, memory)
    print(f"Kul news: {len(news)} | Nayi news: {len(fresh)}")
    for item in fresh:
        print(f"- [{item['source']}] {item['title']}")
    memory = remember(fresh, memory, date.today())
    MEMORY_FILE.write_text(json.dumps(memory, indent=2))


if __name__ == "__main__":
    main()
