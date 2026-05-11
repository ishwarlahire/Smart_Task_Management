# Smart Task Management System

A simple Flask web application for task management with authentication, PostgreSQL support, REST APIs, analytics using Pandas and NumPy, and real-time updates with Flask-SocketIO.

## Features
- User registration, login, logout
- Add, update, delete, and view tasks
- PostgreSQL database integration
- Analytics dashboard using Pandas and NumPy
- WebSocket-based live updates
- Clean responsive HTML/CSS frontend

## Tech Stack
- Python
- Flask
- PostgreSQL
- Flask-Login
- Flask-SQLAlchemy
- Flask-SocketIO
- Pandas
- NumPy
- HTML, CSS, JavaScript

## Project Structure
- `run.py` starts the app
- `app/` contains the Flask package
- `schema.sql` contains database schema
- `templates/` contains UI pages
- `static/` contains CSS

## Setup

### 1. Create virtual environment
```bash
python -m venv venv
```

### 2. Activate it
Windows:
```bash
venv\Scripts\activate
```

### 3. Install requirements
```bash
pip install -r requirements.txt
```

### 4. Create `.env`
Copy `.env.example` to `.env` and update it:
```env
SECRET_KEY=your-secret-key
DATABASE_URL=postgresql://postgres:your_password@localhost:5432/smart_task_db
```

### 5. Create PostgreSQL database
```sql
CREATE DATABASE smart_task_db;
```

### 6. Run the app
```bash
python run.py
```

Open:
```text
http://127.0.0.1:5000
```

## API Endpoints
- `GET /tasks/api`
- `POST /tasks/api`
- `PUT /tasks/api/<task_id>`
- `DELETE /tasks/api/<task_id>`
- `GET /tasks/analytics`

## Demo flow
1. Register a user
2. Login
3. Add a task from the dashboard
4. Update/delete a task
5. Show analytics
6. Mention real-time task updates

## Notes
- Default local fallback uses SQLite only if `DATABASE_URL` is not set.
- For final submission, use PostgreSQL because the assignment requires it.
