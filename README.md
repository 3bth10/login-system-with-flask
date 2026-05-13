# Flask Auth System

A backend authentication and user management API built with Flask.

## Features
- User registration
- User login
- JWT authentication
- Refresh tokens
- Role-based authorization (Admin/User)
- CRUD operations for users
- Password hashing with bcrypt

## Tech Stack
- Python
- Flask
- SQLAlchemy
- Flask-JWT-Extended
- bcrypt
- SQLite / PostgreSQL

## API Endpoints

### Auth
- POST /register
- POST /login
- POST /refresh

### Users
- GET /users
- GET /users/<id>
- POST /users
- PUT /users/<id>
- DELETE /users/<id>

## Installation

```bash
git clone https://github.com/yourusername/flask-auth-system.git
cd flask-auth-system
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```env
SECRET_KEY=your_secret_key
JWT_SECRET_KEY=your_jwt_secret
DATABASE_URL=your_database_url
```

## Run Project

```bash
flask run
```

## Authorization
Some routes are protected with JWT tokens and role-based access.

Admin-only routes require:
- Valid JWT token
- User role = admin

## Future Improvements
- Logout token blacklist
- Email verification
- Password reset
- Unit tests
- API documentation
