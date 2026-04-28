import os
import time


def main() -> None:
    cron = os.getenv("SCRAPE_CRON", "*/15 * * * *")
    print(f"[app] scheduler/orchestrator stub started, SCRAPE_CRON={cron}")
    while True:
        # TODO: enqueue scrape jobs into Redis queue
        time.sleep(30)


if __name__ == "__main__":
    main()

