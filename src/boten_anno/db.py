import os
from typing import Any

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import RowMapping, text, inspect
from sqlalchemy.exc import IntegrityError

from .app_types import Message, MessageType

class AnnoDB:
    def __init__(self, api):
        self._db = SQLAlchemy(api)
        self._api = api

        if self._api.config.get("IS_DB_HELPER"):
            self.__create_tables()

        # loading after db has been initialized
        # because repo-architecture sucks
        self._api.load_pages(self)

    def get_messages(self, limit: int) -> list[Message]:
        sql = text("""
            SELECT * FROM messages
            ORDER BY created_at DESC
            LIMIT :limit
        """)
        result = self._db.session.execute(sql, {"limit": limit}).mappings().all()
        return [self.__row_to_message(row) for row in result]

    def get_messages_by_type(self, message_type: MessageType, limit: int) -> list[Message]:
        sql = text("""
            SELECT * FROM messages
            WHERE message_type = :message_type
            ORDER BY created_at DESC
            LIMIT :limit
        """)
        result = self._db.session.execute(sql, {"message_type": message_type.value, "limit": limit}).mappings().all()
        return [self.__row_to_message(row) for row in result]

    def __row_to_message(self, row: RowMapping) -> Message:
        return Message(
            row["message_type"],
            row["text_fi"],
            row["text_en"],
            row["created_at"]
        )

    def save_message(self, message: Message):
        try:
            sql = text("""
                INSERT INTO messages (message_type, text_fi, text_en, created_at)
                VALUES (:message_type, :text_fi, :text_en, :created_at)
            """)
            self._db.session.execute(
                sql,
                {
                    "message_type": message.message_type.value,
                    "text_fi": message.text_fi,
                    "text_en": message.text_en,
                    "created_at": message.created_at
                },
            )
            self._db.session.commit()

        except IntegrityError as e:
            self._db.session.rollback()

            msg_timestamp = message.created_at
            msg_text = message.text_fi if message.text_fi else message.text_en
            raise ValueError(f"Message with timestamp {msg_timestamp} already exists:\n{msg_text}") from e

    #=== Table creation ===#

    def __create_tables(self):
        print("Creating database...")

        tables_in_db = self.__list_tables()
        
        if len(tables_in_db) > 0:
            print(f"  Tables exist: {', '.join(tables_in_db)}")
            print("  Keeping existing tables. Use src/db_helper.py to drop tables")
            print("Done.")

            return

        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema_sql = f.read().strip()

        sql = text(schema_sql)
        self._db.session.execute(sql)
        self._db.session.commit()

        print("Done.")

    def create_tables_with_confirm(self):
        print("Creating database...")

        tables_in_db = self.__list_tables()

        if len(tables_in_db) > 0:
            print(f"Tables exist: {', '.join(tables_in_db)}")
            confirm = input("Drop existing tables? (y/N): ")
            if confirm.lower() != 'y':
                print("Keeping existing tables.")
                return

            for table in tables_in_db:
                sql = text(f"DROP TABLE {table}")
                self._db.session.execute(sql)
                self._db.session.commit()

            print("Tables dropped.")

        # Read schema from schema.sql file
        schema_path = os.path.join(os.path.dirname(__file__), 'schema.sql')
        with open(schema_path, 'r', encoding='utf-8') as f:
            schema_sql = f.read().strip()

        sql = text(schema_sql)
        self._db.session.execute(sql)
        self._db.session.commit()

        print("Done.")

    def __list_tables(self) -> list[str]:
        inspector = inspect(self._db.engine)
        return inspector.get_table_names()

