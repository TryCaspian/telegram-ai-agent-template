"""Minimal Telegram AI agent, powered by Caspian.

CommClient() reads CASPIAN_API_KEY and CASPIAN_BASE_URL from the environment
or a local .env file. connect_telegram() wires up your bot; the single
on_message handler fires for every inbound message.
"""

import os

from caspian_sdk import CommClient


def respond(text: str) -> str:
    """Turn an inbound message into a reply.

    Right now this just echoes the message back. Replace the body with a call
    to your model / agent logic — take `text` in, return the reply string.

    # ------------------------------------------------------------------
    # PLUG YOUR LLM CALL HERE
    #   reply = my_model.generate(text)
    #   return reply
    # ------------------------------------------------------------------
    """
    return f"You said: {text}"


def main() -> None:
    client = CommClient()

    @client.on_message
    def handle(message):
        message.reply(respond(message.text))

    client.connect_telegram(bot_token=os.environ["TELEGRAM_BOT_TOKEN"])
    print("Listening for Telegram messages… (Ctrl+C to stop)")
    client.listen()


if __name__ == "__main__":
    main()
