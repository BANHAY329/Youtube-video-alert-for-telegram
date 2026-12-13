import html
import os

import feedparser
import requests

TOKEN = os.environ["TOKEN"].strip()
CHAT_ID = os.environ["CHAT_ID"].strip()
CHANNEL_ID = os.environ["CHANNEL_ID"].strip()

last_id = ""
if os.path.exists("last.txt"):
    with open("last.txt") as f:
        last_id = f.read().strip()

feed = feedparser.parse(f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}")
print("Статус:", feed.get("status"), "Видео в ленте:", len(feed.entries))

if feed.entries and feed.entries[0].id != last_id:
    video = feed.entries[0]
    text = f'Вышло новое видео!\n{html.escape(video.title)}\n<a href="{video.link}">Смотреть</a>'
    data = {"chat_id": CHAT_ID, "text": text, "parse_mode": "HTML"}
    response = requests.post(f"https://api.telegram.org/bot{TOKEN}/sendMessage", data=data, timeout=20)
    result = response.json()

    if result["ok"]:
        with open("last.txt", "w") as f:
            f.write(video.id)
        print("Отправлено")
    else:
        raise SystemExit(f"Ошибка Telegram: {result['description']}")
else:
    print("Новых видео нет")