import os
import threading
from http.server import HTTPServer, BaseHTTPRequestHandler
import telebot

TOKEN = "9073735156:AAGBDegTqVswqfC7vchRCnIYPIlkP32OYRg"
ADMIN_USERNAME = "DoctorDiwana93"

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(content_types=['new_chat_members'])
def kick_new_member(message):
    for member in message.new_chat_members:
        if member.id != bot.get_me().id and member.username != ADMIN_USERNAME:
            try:
                bot.ban_chat_member(message.chat.id, member.id)
            except Exception as e:
                print(f"Error: {e}")

@bot.message_handler(func=lambda message: True)
def auto_kick_active(message):
    if message.chat.type in ['group', 'supergroup']:
        chat_id = message.chat.id
        user = message.from_user
        if user.username == ADMIN_USERNAME:
            return
        try:
            admins = [admin.user.id for admin in bot.get_chat_administrators(chat_id)]
            if user.id not in admins:
                bot.ban_chat_member(chat_id, user.id)
        except Exception as e:
            print(f"Error: {e}")

class DummyHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is running!")

def run_server():
    port = int(os.environ.get("PORT", 8080))
    server = HTTPServer(("0.0.0.0", port), DummyHandler)
    server.serve_forever()

if __name__ == "__main__":
    threading.Thread(target=run_server, daemon=True).start()
    print("Bot started...")
    bot.infinity_polling()
