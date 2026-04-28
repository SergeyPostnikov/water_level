import os
import time


def main() -> None:
    api_key_present = bool(os.getenv("FIRECRAWL_API_KEY"))
    print(f"[worker_scrape] started, FIRECRAWL_API_KEY set={api_key_present}")
    while True:
        # TODO: read scrape jobs from Redis, call Firecrawl, persist snapshot to Postgres
        time.sleep(10)


if __name__ == "__main__":
    main()

