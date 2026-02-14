Outlaw Academy — Local Setup & Deploy Notes

Features:
- FanDuel-styled gradient dashboard with course cards
- Progress bars & level-up animations
- Real-time Xterm.js terminal with WebSocket backend (Bash, Python, Kali shells)
- Price display and CashApp donation buttons on courses
- Video player (YouTube or uploaded files)
- Admin panel for managing courses, pricing, and videos

Prerequisites:
- Python 3.10+ (project was built with Python 3.13)
- Docker & Docker Compose (optional, for containerized deployment)
- Virtualenv recommended

Quick local setup (without Docker):
```bash
python -m venv .venv
.\.venv\Scripts\activate   # Windows
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py loaddata courses/fixtures/courses_initial.json
python manage.py createsuperuser
daphne -b 0.0.0.0 -p 8000 OutlawAcademy.asgi:application
```

Then visit:
- Dashboard: http://127.0.0.1:8000/
- Admin: http://127.0.0.1:8000/admin/
- Terminal: http://127.0.0.1:8000/terminal/

Docker setup (dev):
```bash
docker compose up -d
docker compose exec web python manage.py migrate
docker compose exec web python manage.py loaddata courses/fixtures/courses_initial.json
```

Deployment notes:
- `ALLOWED_HOSTS` is currently set to `['*']` for convenience. Lock this down before production.
- Run `python manage.py collectstatic` to gather static files into `staticfiles/`.
- Use Daphne (ASGI server) or gunicorn + gunicorn-worker-async for WebSocket support.
- For production: migrate to PostgreSQL, enable Redis for channel layers, set up SSL/TLS, and use a reverse proxy (Nginx).

Render deployment quickstart:
- Ensure `Procfile`, `build.sh`, and `render.yaml` are present in the repository root.
- In Render dashboard, create a new Web Service and point it to this repo.
- Set environment variables in Render: `SECRET_KEY`, `DATABASE_URL`, and optionally `REDIS_URL`.
- Deploy; Render will run `build.sh` which installs requirements, runs `collectstatic`, and applies migrations.

Media uploads:
- Uploaded videos are served from `/media/` in DEBUG mode. Configure S3 or CDN for production.

Security:
- CORS is enabled for all origins (`CORS_ALLOW_ALL_ORIGINS = True`). Restrict in production.
- Review the `Security Settings` in `OutlawAcademy/settings.py` before deploying.
- Terminal runs in the same process; for production, isolate terminal shells in Docker or a sandbox.

Admin Features:
- Add/edit courses with title, description, level, duration, price, and CashApp tags.
- Upload videos or paste YouTube URLs.
- Mark courses as published/unpublished.

Terminal:
- The terminal page uses Xterm.js (client) + Django Channels (WebSocket) + asyncio subprocess (server).
- Switch between Bash, Python, and Kali shell modes.
- Great for hands-on labs in the browser (emulator/isolated environment recommended for security labs).
