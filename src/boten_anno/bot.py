import os
import dotenv
from telebot import TeleBot
from telebot.types import Message as TGMessage

from .db import AnnoDB
from .api import AnnoAPI
from .app_types import Message, MessageType
from .config import color, EVENT_MATCHES



class AnnoBot:
    def __init__(self, api: AnnoAPI, db: AnnoDB):
        self._bot = TeleBot(api.config["TELEGRAM_BOT_TOKEN"])
        self._api = api
        self._db = db

        self.__load_rules()

    def poll(self):
        print(f"{color.BOLD}Listening for messages...{color.ENDC}")
        self._bot.infinity_polling()

    def __load_rules(self):
        for message_type, regexp in EVENT_MATCHES.items():
            if message_type == MessageType.OTHER:
                continue

            print(f"Loading rule for {message_type}")

            @self._bot.channel_post_handler(regexp=regexp, content_types=['photo','video','text'])
            @self._api.with_context
            def save_message(message: TGMessage, message_type=message_type):
                (text_fi, text_en) = str(message.text), str(message.text)
                created_at = message.date
                msg = Message(message_type, text_fi, text_en, created_at)

                print(f"[{created_at}] Saving {message_type.value}: {text_fi[:12]}")
                self._db.save_message(msg)

        print(f"Loading rule for other")

        @self._bot.channel_post_handler(func=lambda msg: True)
        @self._api.with_context
        def dont_save(message: TGMessage):
            message_type = MessageType.OTHER

            print(f"[{message.date}] Not saving {message_type.value}")

if __name__ == "__main__":
    dotenv.load_dotenv()
    _token = os.environ.get("TELEGRAM_BOT_TOKEN")

    annobot = TeleBot(_token)
    annobot.start()
