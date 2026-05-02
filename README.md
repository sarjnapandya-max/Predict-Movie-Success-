# 🎬 Movie Success Prediction

A Django web application that predicts movie success using data mining and user ratings.

## Features

- **User side**: Browse movies, rate them across multiple categories (acting, songs, graphics, direction), view analytics and pie charts
- **Admin side**: Manage movies, songs, ratings, users, inquiries, and feedback
- **Prediction**: Aggregates user ratings to generate movie success scores

## Tech Stack

- Python + Django 4.x
- SQLite (default) or MySQL
- HTML/CSS/Bootstrap frontend

## Setup & Run

```bash
# 1. Clone the repo
git clone <your-repo-url>
cd movie_prediction

# 2. Create virtual environment
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run migrations
python manage.py migrate

# 5. Create a superuser (for admin panel)
python manage.py createsuperuser

# 6. Start the server
python manage.py runserver
```

Then open: http://127.0.0.1:8000/

## URLs

| URL | Description |
|-----|-------------|
| `/` | Home page (redirects to user home) |
| `/user/home/` | User-facing home |
| `/user/register/` | Register |
| `/user/login/` | Login |
| `/user/movies/` | Browse movies |
| `/myadmin/login/` | Admin login |
| `/myadmin/dashboard/` | Admin dashboard |

## Database

Uses SQLite by default. Database files and uploaded media are ignored by Git.
To switch to MySQL, update `DATABASES` in `movie_prediction/settings.py`.
