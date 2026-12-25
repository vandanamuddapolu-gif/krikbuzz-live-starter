# Krikbuzz Live

A live cricket match centre. Work in progress.

## Setup (Windows)

```
cd backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000

## Setup (Amazon Linux 2023)

```
sudo dnf install -y python3.12
cd backend
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py runserver
```

## Test logins

TODO

## Feature status

| Feature | Status |
|---|---|
| Match and Ball models | Done |
| Ball simulator | Not started |
| WebSocket live updates | Not started |
| Catch-up after reconnect | Not started |
| Login | Not started |
| Scoreboard and ball feed | Not started |
| Predictions and leaderboard | Not started |
| Fan chat and moderation | Not started |
| AI commentary and Ask the match | Not started |

## AI usage log

| Date | Tool | What it did |
|---|---|---|
| 25 Dec | Claude | Generated the starter project: Django setup, folders, Match and Ball models, README and ARCHITECTURE templates |
| 25 Dec | Claude | Wrote play_ball in simulator.py and explained it |