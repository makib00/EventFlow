# EventFlow

EventFlow is a simple web application for event registration.

Organizers can create events and see registrations. Visitors can view events and register without an account.

## Technologies

- Frontend: HTML, CSS, Bootstrap
- Backend: Python, Flask
- Database: PostgreSQL

## Features

- View events
- Create events
- Register for events
- Check available places
- View registrations
- Cancel registrations
- Organizer and admin login

## Run locally

1. Install Python and PostgreSQL.
2. Create a PostgreSQL database named `eventflow`.
3. In the project root, copy `.env.example` to `.env`. Update `DATABASE_URL` with your PostgreSQL credentials and set `SECRET_KEY` to a long random value.
4. Open the project in VS Code.
5. Open a Git Bash terminal in the `backend` folder.
6. Create a virtual environment with `python -m venv .venv`.
7. Activate it with `source .venv/Scripts/activate`.
8. Install dependencies with `pip install -r requirements.txt`.
9. Create the database tables with `flask --app app init-db`.
10. Create an organizer account with `flask --app app create-organizer` and follow the prompts.
11. Start the application with `python app.py`.
12. Open [http://127.0.0.1:5000/](http://127.0.0.1:5000/) in your browser.

## Documentation

- [Project idea](docs/01-zasnova-resitve.md)
- [Features](docs/02-funkcionalnosti-in-obseg.md)
- [Data model](docs/03-podatkovni-model.md)
- [Architecture](docs/04-arhitektura-in-tehnoloski-sklad.md)
- [User stories](docs/05-uporabniske-zgodbe.md)
- [Wireframes](docs/06-wireframes.md)
