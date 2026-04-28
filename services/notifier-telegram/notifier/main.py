import os
import time


def main() -> None:
    chat_id = os.getenv("TELEGRAM_CHAT_ID", "")
    print(f"[notifier] started, chat_id={chat_id}")
    while True:
        # TODO: consume notify jobs from Redis and send Telegram messages
        time.sleep(5)


if __name__ == "__main__":
    main()

