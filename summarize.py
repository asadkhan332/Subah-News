"""Marhala 4: AI se Roman Urdu summary."""
import html
import json
import os
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

from memory import collect, load_memory, only_new

MODEL = os.environ.get("GEMINI_MODEL", "gemini-3.8-flash")


def clean(text):
    return " ".join(re.sub(r"<[^>]+>", " ", html.unescape(text)).split())[:600]


def build_prompt(news):
    rules = Path("instructions.txt").read_text()
    items = [
        {"id": i, "source": n["source"], "title": n["title"], "text": clean(n["text"])}
        for i, n in enumerate(news)
    ]
    return rules + "\nNEWS DATA:\n" + json.dumps(items, ensure_ascii=False)


def ask_ai(prompt):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent"
    body = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"responseMimeType": "application/json"},
    }
    request = urllib.request.Request(
        url,
        data=json.dumps(body).encode(),
        headers={
            "Content-Type": "application/json",
                        "x-goog-api-key": os.environ["GEMINI_API_KEY"].strip(),
        },
    )
    for attempt in range(3):
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                data = json.load(response)
            return json.loads(data["candidates"][0]["content"]["parts"][0]["text"])
        except urllib.error.HTTPError as error:
            if error.code in (429, 500, 503) and attempt < 2:
                time.sleep(30)
                continue
            raise SystemExit(f"AI error {error.code}: {error.read().decode()[:500]}")


def render(answer, news):
    lines = []
    for number, item in enumerate(answer["news"], 1):
        source = news[item["id"]]
        lines += [
            f"{number}. {item['headline']}",
            f"   {item['summary']}",
            f"   Kyun aham: {item['why']}",
            f"   {source['source']}: {source['link']}",
            "",
        ]
    lines.append("VALUATION")
    for item in answer.get("valuation", []):
        lines.append(f"- {item['text']} ({news[item['id']]['link']})")
    if not answer.get("valuation"):
        lines.append("- Aaj koi pakki valuation news nahi mili")
    return "\n".join(lines)


def main():
    news = only_new(collect(), load_memory())
    if not news:
        raise SystemExit("Koi nayi news nahi")
    print(render(ask_ai(build_prompt(news)), news))


if __name__ == "__main__":
    main()
