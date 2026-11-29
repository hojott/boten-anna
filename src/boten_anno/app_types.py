from enum import Enum

class Message:
    def __init__(self, message_type: MessageType, text_fi: str, text_en: str, created_at: int):
        self.message_type = message_type
        self.text_fi = text_fi
        self.text_en = text_en
        self.created_at = created_at

class MessageType(Enum):
    # will be shown on website
    INFO = "info"
    EVENT_AD = "event_ad"

    # will not be shown, will be saved
    BOARD_MEETING = "board_meeting"
    NEW_EVENT = "new_event"
    REGISTERATION_OPEN = "registration_open"
    EVENTS_TODAY = "events_today"
    RECRUIMENT = "recruitment"

    # will not be saved
    OTHER = "other"
