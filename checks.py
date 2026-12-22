"""Marhala 5: bhejne se pehle digest check karna."""
import re

from fetch_news import SOURCES
from memory import collect, load_memory, only_new
from summarize import ask_ai, build_prompt, clean, render

MIN_NEWS = 3


def numbers(text):
    return {n.replace(",", "") for n in re.findall(r"\d+(?:[.,]\d+)*", text)}


def unknown_numbers(written, source):
    return sorted(numbers(written) - numbers(source["title"] + " " + clean(source["text"])))


def check_items(items, fields, news, warnings):
    good, used = [], set()
    for item in items:
        number = item.get("id")
        if not isinstance(number, int) or not 0 <= number < len(news):
            warnings.append(f"Ghalat id wali news hata di: {number}")
            continue
        if number in used or not all(item.get(f) for f in fields):
            warnings.append(f"Adhoori ya dobara aayi news hata di: {number}")
            continue
        used.add(number)
        item = dict(item)
        bad = unknown_numbers(" ".join(str(item[f]) for f in fields), news[number])
        if bad:
            item[fields[-1]] = f"{item[fields[-1]]} [CHECK KAREIN, number source mein nahi mila: {', '.join(bad)}]"
            warnings.append(f"Number tasdeeq nahi hua ({news[number]['source']}): {', '.join(bad)}")
        good.append(item)
    return good


def check(answer, news):
    warnings = []
    checked = {
        "news": check_items(answer.get("news", []), ["headline", "summary", "why"], news, warnings),
        "valuation": check_items(answer.get("valuation", []), ["text"], news, warnings),
    }
    if len(checked["news"]) < MIN_NEWS:
        warnings.append(f"Sirf {len(checked['news'])} news bani hain")
    for source in SOURCES:
        if not any(n["source"] == source for n in news):
            warnings.append(f"{source} se koi nayi news nahi aayi")
    return checked, warnings


def build_digest():
    news = only_new(collect(), load_memory())
    if not news:
        raise SystemExit("Koi nayi news nahi")
    answer, warnings = check(ask_ai(build_prompt(news)), news)
    top = "".join(f"WARNING: {w}\n" for w in warnings)
    return (top + "\n" if top else "") + render(answer, news), news


if __name__ == "__main__":
    print(build_digest()[0])
