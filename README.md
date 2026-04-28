# water_level_bot MVP

## Structure

- `docker-compose.yml`
- `services/app`
- `services/worker-scrape`
- `services/notifier-telegram`

## Quick start

1. Copy `.env.example` to `.env` and fill values.
2. Run:

```bash
docker compose up -d --build
```

3. Check logs:

```bash
docker compose logs -f app worker_scrape notifier_telegram
```

