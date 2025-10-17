import requests

# Replace with your actual bot token
BOT_TOKEN = "7478845677:AAEqBd0d0t6E8MkWkUqzAltTgrtzeLjvBzQ"

# List of chat IDs (add more if needed)
GROUP_CHAT_IDS = ["-1002417174369"]
USER_CHAT_IDS = ["1990260859", "5749535084", "5276804493"]

def send_telegram_alert(message):
    # Send to all group chats
    for group_id in GROUP_CHAT_IDS:
        url_group = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage?chat_id={group_id}&text={message}"
        requests.get(url_group)
    
    # Send to all individual users
    for user_id in USER_CHAT_IDS:
        url_user = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage?chat_id={user_id}&text={message}"
        requests.get(url_user)
