from functools import wraps
from flask import Flask, request
from waitress import serve

from boten_anno.db import AnnoDB
from .config import BOT_TOKEN, DATABASE_URL, PROD, color
from .app_types import MessageType, Message

class AnnoAPI(Flask):
    def __init__(self):
        super().__init__("boten-anno")
        self.config["PROD"] = PROD
        self.config["TELEGRAM_BOT_TOKEN"] = BOT_TOKEN
        self.config["SQLALCHEMY_DATABASE_URI"] = DATABASE_URL

        self.json.ensure_ascii = False

    def serve(self):
        if self.config.get("PROD"):
            print(f"{color.BOLD}Starting API server...{color.ENDC}")
            serve(self, host="0.0.0.0", port=8080)
        else:
            self.run(debug=True)

    def load_pages(self, db: AnnoDB):

        @self.route("/ping")
        def ping():
            return { "status": "pong" }

        @self.route("/api/v1/messages")
        def get_messages():
            limit = request.args.get("limit", default=20, type=int)
            message_type = request.args.get("type", default=None, type=str)

            if message_type is None:
                messages = db.get_messages(limit)

            elif message_type not in MessageType:
                return { "error": f"Invalid message type: {message_type}" }, 400

            else:
                print(f"Fetching messages of type: {message_type}")
                message_type = MessageType(message_type) # i <3 type safety
                messages = db.get_messages_by_type(message_type, limit)

            return [ message.__dict__ for message in messages ]

    def with_context(self, func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            with self.app_context():
                return func(*args, **kwargs)
        return wrapper