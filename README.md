# Little Lemon Backend Capstone

A Django and Django REST Framework project for managing Little Lemon restaurant menus and table bookings. It includes a restaurant website, a JSON API, and MySQL persistence.

## Features

- Browse menu items and submit a reservation through the website.
- Create, list, retrieve, update, and delete menu items and bookings through the API.
- Filter bookings by date. The API defaults to today when no date is supplied.
- Validate guest counts in the booking form and API.
- Run the automated test suite with an in-memory SQLite database.

## Project structure

```text
api/          REST serializers, views, routes, and tests
config/       Django settings, root routes, and test settings
restaurant/   Models, migrations, forms, website views, and templates
manage.py     Django management entry point
```

## Local setup

Use Python 3.14, which was used for the local test run, and MySQL for the default application database.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

Create a MySQL database named `littlelemon` and configure the database connection in `config/settings.py` for your local MySQL instance. Then run

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py createsuperuser
```

The website's menu and booking views call the local API using the account named by `USERNAME` and `PASSWORD` in a local `.env` file. Set these to the account you created before starting the server.

```powershell
.\.venv\Scripts\python.exe manage.py runserver
```

Open http://127.0.0.1:8000/ for the website. The booking form is at `/book/` and the reservations page is at `/bookings/`.

## API routes

| Route | Methods | Purpose |
| --- | --- | --- |
| `/api/menu-items` | GET, POST | List or create menu items |
| `/api/menu-items/<id>` | GET, PUT, PATCH, DELETE | Manage one menu item |
| `/api/bookings` | GET, POST | List today's bookings or create a booking |
| `/api/bookings?date=YYYY-MM-DD` | GET | List bookings for a date |
| `/api/bookings/<id>` | GET, PUT, PATCH, DELETE | Manage one booking |
| `/api/token/login/` | POST | Obtain a token pair |
| `/api/token/refresh/` | POST | Refresh an access token |

Example booking payload

```json
{
  "name": "Alex",
  "no_of_guests": 4,
  "booking_date": "2030-05-12"
}
```

## Tests

The test settings use SQLite in memory and do not require a running MySQL server.

```powershell
.\.venv\Scripts\python.exe manage.py test --settings=config.test_settings
```

The existing API tests cover menu and booking CRUD. Additional tests cover guest-count validation and date filtering.
