import asyncio

from .api import AnnoAPI
from .db import AnnoDB
from .bot import AnnoBot
from .config import color

async def app(module: "poll"|"serve"|"both"):
    print(f"{color.BOLD}Creating API...{color.ENDC}")
    api = AnnoAPI()
    print(f"API created with name: {api.name}")

    with api.app_context():
        print(f"{color.BOLD}Initializing database...{color.ENDC}")
        db = AnnoDB(api)
        print(f"Database initialized with URL: {api.config['SQLALCHEMY_DATABASE_URI']}")

        print(f"{color.BOLD}Initializing bot...{color.ENDC}")
        bot = AnnoBot(api, db)
        print(f"Bot initialized with token: {api.config['TELEGRAM_BOT_TOKEN'][0:11]+"x"*(len(api.config['TELEGRAM_BOT_TOKEN'])-11)}")

        if module == "poll":
            await asyncio.to_thread(bot.poll)

        elif module == "serve":
            await asyncio.to_thread(api.serve)

        else:
            await asyncio.gather(
                asyncio.to_thread(bot.poll),
                asyncio.to_thread(api.serve)
            )

def main():
    asyncio.run(app("both"))

def server():
    asyncio.run(app("serve"))

def bot():
    asyncio.run(app("poll"))
