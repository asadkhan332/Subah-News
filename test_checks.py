"""Jaan boojh kar ghalti dekar checks ko azmana."""
from checks import check

NEWS = [{"source": "CNBC", "title": "Deal for $993 million", "text": "Price rose 2,000 points", "link": "L"}]


def run(summary, number=0):
    item = {"id": number, "headline": "h", "summary": summary, "why": "w"}
    return check({"news": [item]}, NEWS)


answer, warnings = run("Deal $993 million, 2000 points")
assert not any("tasdeeq" in w for w in warnings), "sahi number par warning aa gayi"

answer, warnings = run("Deal $999 million")
assert any("999" in w for w in warnings), "ghalat number pakra nahi gaya"
assert "CHECK KAREIN" in answer["news"][0]["why"]

answer, warnings = run("x", number=50)
assert answer["news"] == [], "naqli id wali news nahi hati"
assert any("Sirf 0" in w for w in warnings)

print("Saare checks pass")
