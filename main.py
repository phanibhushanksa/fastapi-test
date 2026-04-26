import datetime
import re
from collections import Counter

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class TextInput(BaseModel):
    text: str


@app.get("/greeting")
def greeting(name: str = "World"):
    return {"message": f"Hello, {name}!"}


@app.get("/timezone")
def timezone():
    now = datetime.datetime.now().astimezone()
    tz = now.tzinfo
    tz_name = str(tz)
    utc_offset = now.strftime("%z")
    # Format offset as +HH:MM or -HH:MM
    if utc_offset:
        utc_offset = f"{utc_offset[:3]}:{utc_offset[3:]}"
    return {"timezone": tz_name, "utc_offset": utc_offset}


@app.post("/analyze")
def analyze(body: TextInput):
    text = body.text
    words = re.findall(r"\b\w+\b", text.lower())
    sentences = re.split(r"[.!?]+", text.strip())
    sentences = [s for s in sentences if s.strip()]
    top_words = Counter(words).most_common(5)
    reading_time_seconds = round(len(words) / (200 / 60))  # ~200 wpm

    return {
        "char_count": len(text),
        "word_count": len(words),
        "sentence_count": len(sentences),
        "top_words": [{"word": w, "count": c} for w, c in top_words],
        "estimated_reading_seconds": reading_time_seconds,
    }
