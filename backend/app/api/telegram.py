# telegram.py
import os
import httpx
from fastapi import APIRouter
import re
from typing import List

# Load Telegram bot token
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "YOUR_TELEGRAM_BOT_TOKEN")

router = APIRouter()


async def send_telegram_notification(telegram_id: int, message: str):
    """
    Helper function to send a message via Telegram bot API.
    """
    url = f"https://api.telegram.org/bot{TELEGRAM_BOT_TOKEN}/sendMessage"
    payload = {
        "chat_id": telegram_id,
        "text": message
    }
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(url, json=payload)
            response.raise_for_status()
            print(f"Notification sent to {telegram_id}: {message}")
    except httpx.HTTPStatusError as e:
        print(f"Failed to send Telegram notification: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")


@router.post("/webhook/")
async def telegram_webhook(update: dict):
    """
    Endpoint to receive updates from the Telegram bot.
    """
    # Check for new messages
    if "message" not in update or "text" not in update["message"]:
        return {"message": "No new message"}

    message = update["message"]
    text = message["text"]
    chat_id = message["chat"]["id"]

    # Check if the bot was mentioned in the message
    bot_username = "WorkHelper"
    if f"@{bot_username}" in text:
        mentioned_users = re.findall(r'@(\w+)', text)
        mentioned_users = [user for user in mentioned_users if user != bot_username]

        if mentioned_users:
            # Construct the deep link to the mini-app
            app_url = "https://atwtask.ru"
            task_creation_link = f"{app_url}/create-task?source_message_id={message['message_id']}&chat_id={chat_id}"

            response_message = f"Я вижу, вы упомянули пользователей: {', '.join(mentioned_users)}. Хотите создать задачу? [Создать задачу]({task_creation_link})"

            await send_telegram_notification(chat_id, response_message)

    return {"message": "Webhook processed successfully"}
