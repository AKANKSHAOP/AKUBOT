import telebot
import requests
import json

# Replace 'YOUR_TELEGRAM_BOT_TOKEN' with your actual bot token
BOT_TOKEN = 'YOUR_TELEGRAM_BOT_TOKEN'
bot = telebot.TeleBot(BOT_TOKEN)

# Dictionary to store user-specific data
user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    """Handles the /start command, prompting the user for their mobile number."""
    bot.reply_to(message, "Please enter your mobile number (including country code):")
    bot.register_next_step_handler(message, get_mobile_number)

def get_mobile_number(message):
    """Gets the mobile number from the user and prompts for the custom SMS hash ID."""
    user_id = message.from_user.id
    user_data[user_id] = {'phoneno': message.text.strip()}
    bot.reply_to(message, "Please enter your custom MSG:")
    bot.register_next_step_handler(message, get_hash_id)

def get_hash_id(message):
    """Gets the custom SMS hash ID from the user and sends the request."""
    user_id = message.from_user.id
    user_data[user_id]['hash_id'] = message.text.strip()

    # Prepare the request payload
    payload = json.dumps({
        "phoneno": user_data[user_id]['phoneno'],
        "platform_name": "hipi",
        "hash_id": user_data[user_id]['hash_id']
    })
    headers = {
        'Content-Type': 'application/json',
        'device_id': 'hipi-27396a3f-53af-42de-a515-15be31bfb07d',
        'esk': 'aGlwaS0yNzM5NmEzZi01M2FmLTQyZGUtYTUxNS0xNWJlMzFiZmIwN2RfX2dCUWFaTGlOZEdOOVVzQ0taYWxvZ2h6OXQ5U3RXTFNEX18xNzU2MDU0Nzk3MTA1',
        'platform': 'hipi'
    }

    # Send the request
    try:
        response = requests.post("https://auth.zee5.com/v1/user/sendotp", headers=headers, data=payload)
        bot.reply_to(message, f"Response from server: {response.text}")
    except Exception as e:
        bot.reply_to(message, f"An error occurred: {str(e)}")

# Start the bot
bot.infinity_polling()



