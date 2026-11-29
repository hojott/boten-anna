from os import getenv
from dotenv import load_dotenv

from .app_types import MessageType

load_dotenv()

PROD = getenv("PROD") == "true"
BOT_TOKEN = getenv("TELEGRAM_BOT_TOKEN")
DATABASE_URL = getenv("DATABASE_URL")

print("Production evironment:", "True" if PROD else "false")


EVENT_MATCHES = {
    # the order of the regexes matters, as they are checked in order
    MessageType.BOARD_MEETING: r"^📯 TKO-älyn hallituksen kokous (\d+)\/(\d+) on alkamassa!",
    MessageType.NEW_EVENT: r"^Uusia? tapahtumi?a:",
    MessageType.REGISTERATION_OPEN: r"^Ilmo aukeaa (\d+):(\d+):",
    MessageType.EVENTS_TODAY: r"^Tänään:",
    MessageType.RECRUIMENT: r"^New career opportunities on the job board!",
    
    MessageType.EVENT_AD: r"(.*MITÄ(.|\n)*(MISSÄ|MILLOIN)(.|\n)*(MISSÄ|MILLOIN).*|.*WHAT(.|\n)*(WHERE|WHEN)(.|\n)*(WHERE|WHEN).*|.*tko-aly.fi/event/\d+.*|.*members.tko-aly.fi/calendar_events/view/\d+.*)",
    MessageType.INFO: r".*",

    MessageType.OTHER: ""
}

class color:
   PURPLE = '\033[95m'
   CYAN = '\033[96m'
   DARKCYAN = '\033[36m'
   BLUE = '\033[94m'
   GREEN = '\033[92m'
   YELLOW = '\033[93m'
   RED = '\033[91m'
   BOLD = '\033[1m'
   UNDERLINE = '\033[4m'
   ENDC = '\033[0m'
