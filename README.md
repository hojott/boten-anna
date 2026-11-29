# Boten Anno - tkt-announcements microservice

## Running
1. Get a bot token from @BotFather
2. `cp .env.example .env`
3. Add the token to .env
4. `uv sync`
5. `uv run boten-anno`

## Using in Telegram
Create a bot in @BotFather and copy the bot_token into `.env`.

Add the bot as an admin to a channel. It doesn't need any admin rights.

## Using the API
The API has two endpoints

### `GET /ping`

Returns `{"status": "pong"}`

### `GET /api/v1/messages`

Returns 20 latest messages stored in database.

```
[
    {
        "created_at":1795928842,
        "message_type":"info",
        "text_en":"Hello world",
        "text_fi":"Hei maailma"
    }
]
```

Message types are defined by ![MessageType](src/boten_anno/app_types.py).
The messages can be filtered by `?type=message_type` and limit by `limit=30`.

## Roadmap

Currently needs:
- Add docker image
- Split message text at translation
- Switch to Telethon for easier access to channels
- Improve event advertisement detection
- Make code better

## Licence
Unlicensed - basically do watever you whant