# ShopFlow

ShopFlow is a small Django e-commerce and inventory management lab repository for testing repository-aware code review tools. It uses Django, Django ORM, SQLite, Django templates, HTML, CSS, and local-only simulated payments.

## Run locally

```powershell
py -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

## Demo accounts

The seed command creates:

- `alice / password123`
- `bob / password123`
- `carol / password123`

These are synthetic local accounts only.

## Verification

```powershell
python manage.py check
python manage.py test
python manage.py makemigrations --check --dry-migration
```
