# Jainam Mistry — Developer Portfolio (Django + Tailwind)

Single-page portfolio. Project package `blogApp/`, app `home/`, Tailwind app `theme/`.
All copy lives in **`home/content.py`** — edit there, not in templates.

## Run locally
```bash
python -m venv venv && source venv/bin/activate      # Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                  # DJANGO_DEBUG=True for local dev
python manage.py migrate
python manage.py runserver                            # http://127.0.0.1:8000
```
The compiled CSS is committed (`theme/static/css/dist/styles.css`), so Node is only needed to change styling:
```bash
cd theme/static_src && npm install
npm run build        # one-off (minified)     |   npm run dev   # watch mode
```
(`python manage.py tailwind install|build|start` also works.)

## Resume PDF
Your real resume is already at **`static/files/Jainam_Mistry_Resume.pdf`**. To update it, replace that file
(keep the name) and redeploy. Buttons point to `/resume/`, which serves it as a download named
`Jainam_Mistry_Resume.pdf`; if the file is missing, visitors get a friendly fallback page instead.

## Contact form
Messages are validated, CSRF-protected, rate-limited (5/hour/IP), honeypot-protected and **always saved** to the
database (view in `/admin/` → Contact messages; `python manage.py createsuperuser`). Email notification is sent when
`EMAIL_HOST_USER` / `EMAIL_HOST_PASSWORD` are set (use a Gmail *app password*); otherwise it prints to the console.

## Deploy (Render / Railway / Heroku-style)
Set env vars: `DJANGO_SECRET_KEY`, `DJANGO_ALLOWED_HOSTS=yourdomain.com`, `DJANGO_CSRF_TRUSTED_ORIGINS=https://yourdomain.com`,
`DATABASE_URL` (Postgres recommended — SQLite on ephemeral disks loses messages), optional email vars, and leave `DJANGO_DEBUG` unset.
- Build: `pip install -r requirements.txt && python manage.py collectstatic --noinput && python manage.py migrate`
- Start: `gunicorn blogApp.wsgi` (see `Procfile`). Static files are served by WhiteNoise.
- Add `psycopg2-binary` to requirements if using Postgres.

## Tests
`python manage.py test` (13 tests: routes, resume download + fallback, contact validation/CSRF/honeypot/throttle).
