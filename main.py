import html
import json
import os
import time
from datetime import datetime
from zoneinfo import ZoneInfo

import requests
from bs4 import BeautifulSoup

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")
if not TOKEN:
    raise ValueError("TELEGRAM_BOT_TOKEN environment variable is not set!")

BASE_URL = f"https://api.telegram.org/bot{TOKEN}"
DAILY_WORD_URL = "https://www.vocabulary.com/word-of-the-day/"
GROUPS_FILE = os.getenv("GROUPS_FILE", "groups.json")

LAST_WOTD_DATE = None


def date_now(tz_name: str = "Asia/Tehran"):
    return datetime.now(ZoneInfo(tz_name)).date()


def get_groups():
    if not os.path.exists(GROUPS_FILE):
        return {}

    with open(GROUPS_FILE, "r") as f:
        return json.load(f)


def save_groups(groups):
    with open(GROUPS_FILE, "w") as f:
        json.dump(groups, f, indent=4)


def update_groups():
    response = requests.get(f"{BASE_URL}/getUpdates")
    data = response.json()

    if not data.get("ok"):
        print("Telegram API error:", data)
        return {}

    updates = data["result"]
    groups = get_groups()

    for update in updates:
        msg = (
            update.get("message")
            or update.get("my_chat_member")
            or update.get("channel_post")
        )

        if not msg:
            continue

        chat = msg.get("chat", {})

        if chat.get("type") in ("group", "supergroup"):
            groups[str(chat["id"])] = chat.get("title", "Unknown")

    save_groups(groups)
    return groups


def send_message_to_all_groups(
    message: str,
    link: str | None = None,
    link_btn_text: str | None = None,
):
    groups = update_groups()
    global LAST_WOTD_DATE
    if not groups:
        print("No groups found!")
        return

    for chat_id, title in groups.items():
        if link and link_btn_text:
            safe_url = html.escape(link, quote=True)
            safe_btn_text = html.escape(link_btn_text)
            rich_html = f'{message}<tg-button-row><tg-button type="url" style="primary" url="{safe_url}">{safe_btn_text}</tg-button></tg-button-row>'

            url = f"{BASE_URL}/sendRichMessage"
            payload = {
                "chat_id": chat_id,
                "rich_message": {
                    "html": rich_html,
                },
            }
        else:
            url = f"{BASE_URL}/sendMessage"
            payload = {
                "chat_id": chat_id,
                "text": message,
            }

        response = requests.post(url, json=payload)

        if response.ok:
            print(f"Sent to: {title}")
            LAST_WOTD_DATE = date_now()

        else:
            print(f"Failed: {title} - {response.text}")


def daily_word_handler():

    response = requests.get(DAILY_WORD_URL)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    word_element = soup.select_one("a.word-of-the-day")
    if word_element:
        message = ""
        wotd = word_element.get_text(strip=True)

        explantion = soup.select_one("p.txt-wod-usage").get_text()

        wotd_link = f"https://www.vocabulary.com{word_element['href']}"

        message += f"Word Of The Day Is {wotd}<br>"
        message += f"<blockquote>{explantion}</blockquote>"
        send_message_to_all_groups(
            message,
            link=wotd_link,
            link_btn_text=f"More About {wotd}",
        )
    else:
        message = "Oops. i was unable to fetch today's word. please let Tori know about this so he can fix me <3"
        send_message_to_all_groups(message)


def main():
    # big brain move i know :D
    while True:
        if date_now() != LAST_WOTD_DATE:
            daily_word_handler()
            print(f"Today's Word Have been Sent {date_now()}")

        print("Start Waiting for 3h")
        time.sleep(3 * 60 * 60)


if __name__ == "__main__":
    main()
