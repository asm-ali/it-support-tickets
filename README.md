# IT-қолдау өтінімдерін тіркеу жүйесі

Django жобасы: өтінімдерді тіркеу, қарау, өзгерту және жою (CRUD), басымдық пен мәртебе бойынша сүзу, іздеу.
Конфигурация `.env` арқылы басқарылады, оқиғалар журналға жазылады, жоба Render-ге орналастыруға дайын.

**Түстер:** `#050B1E` · `#193060` · `#315381` · `#859FC0` · `#CEE0F4`

## Мүмкіндіктер
- Өтінім моделі: тақырып, сипаттама, басымдық (Төмен/Орташа/Жоғары), мәртебе (Жаңа/Орындалуда/Аяқталды). Жаңа өтінімнің мәртебесі — «Жаңа».
- ModelForm арқылы өтінім беру, `clean_title()` — тақырып кемінде 5 таңба.
- Өтінімдер тізімі, толық қарау, өңдеу, жою, мәртебені тез өзгерту.
- Журнал: `INFO` — «Өтінім сақталды» + ID; `WARNING` — «Өтінім формасы тексеруден өтпеді».

## Жергілікті іске қосу (macOS / Linux)
```bash
cd it-support-tickets
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp .env.example .env   # содан кейін SECRET_KEY мәнін толтырыңыз (төменде)
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```
Браузерде: http://127.0.0.1:8000/

SECRET_KEY жасау:
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Админ-панель үшін: `python manage.py createsuperuser`, содан кейін `/admin/`.

Тесттер: `python manage.py test`

## Конфигурация (.env)
| Айнымалы | Мағынасы |
|---|---|
| `SECRET_KEY` | Django құпия кілті |
| `DEBUG` | `True` жергілікті, `False` бұлтта |
| `ALLOWED_HOSTS` | Үтір арқылы домендер |
| `DATABASE_URL` | Тек бұлтта: PostgreSQL (жоқ болса SQLite) |

## Render-ге орналастыру
1. GitHub-қа жүктеңіз (`.env` жүктелмейді — `.gitignore`-да).
2. Render → New → **PostgreSQL**. **Internal Database URL** көшіріңіз.
3. Render → New → **Web Service** (сол аймақ, GitHub репозиторийі):
   - Runtime: `Python 3`
   - Build Command: `bash build.sh`
   - Start Command: `gunicorn config.wsgi:application --bind 0.0.0.0:$PORT`
4. Environment: `SECRET_KEY` (жаңа кілт), `DEBUG=False`, `ALLOWED_HOSTS=<қосымша>.onrender.com` (`https://`-сіз), `DATABASE_URL`.
5. Deploy → Logs бөлімінде INFO/WARNING жазбаларын тексеріңіз.

## Қатені журналдан анықтау (DisallowedHost)
`.env`: `DEBUG=False`, `ALLOWED_HOSTS=localhost` → `http://127.0.0.1:8000/` ашсаңыз, браузерде **400 Bad Request**, терминалда `DisallowedHost` шығады.
Себебі: сұраныстағы `127.0.0.1` хосты `ALLOWED_HOSTS` тізімінде жоқ.
Түзету: `ALLOWED_HOSTS=localhost,127.0.0.1`, серверді қайта іске қосу.
(`DEBUG=False` кезінде статика үшін алдымен `python manage.py collectstatic --noinput` орындаңыз.)
