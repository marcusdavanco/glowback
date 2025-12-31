# Glowback

Glowback is a REST API built with Flask that manages messages. The application allows you to create, read, update, and delete messages, as well as check the health of the application.

## Presentation Video
https://youtu.be/3Iqh9XjjfCg

## Features

- **Message Management**: Complete CRUD operations for messages
- **Health Check**: Endpoint to verify application status
- **Timestamps**: Automatic tracking of creation and update dates
- **Enabled Status**: Control for activating/deactivating messages

## Requirements

- Python 3.7+
- SQLAlchemy
- Flask
- Flake8 (for linting)

## Installation

1. **Clone or navigate to the project directory:**

```bash
cd /home/md/www/glowback
```

2. **Create a virtual environment:**

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**

```bash
pip install -r requirements.txt
```

4. **Set up the database:**

```bash
python src/db/init_db.py
```

## Running

### Development Mode

To start the server in debug mode:

```bash
python src/main.py
```

The application will be available at `http://localhost:5000`

### Production Mode

For production use, use a WSGI server like Gunicorn:

```bash
gunicorn -w 4 -b 0.0.0.0:5000 src.server:app
```

## Endpoints

### Health Check

**GET `/health`**

Checks if the application is operational.

```bash
curl http://localhost:5000/health
```

**Response:**
```json
{
  "status": "OK",
  "timestamp": "2025-12-31T10:30:00.123456"
}
```

---

### Get Random Message

**GET `/message`**

Returns a random message from the database.

```bash
curl http://localhost:5000/message
```

**Response (200):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "text": "Motivational message",
  "enabled": true,
  "created_at": "2025-12-31T10:00:00.000000",
  "updated_at": "2025-12-31T10:00:00.000000"
}
```

**Response (404):**
```json
{
  "error": "No message found"
}
```

---

### Create Message

**POST `/message`**

Creates a new message.

```bash
curl -X POST http://localhost:5000/message \
  -H "Content-Type: application/json" \
  -d '{"text": "New message"}'
```

**Request Body:**
```json
{
  "text": "Message content"
}
```

**Response (201):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "text": "Message content",
  "enabled": true,
  "created_at": "2025-12-31T10:30:00.000000",
  "updated_at": "2025-12-31T10:30:00.000000"
}
```

**Response (400):**
```json
{
  "error": "Missing 'text'"
}
```

---

### Update Message

**PUT `/message/<id>`**

Updates an existing message.

```bash
curl -X PUT http://localhost:5000/message/123e4567-e89b-12d3-a456-426614174000 \
  -H "Content-Type: application/json" \
  -d '{"text": "Updated text", "enabled": false}'
```

**Request Body:**
```json
{
  "text": "Updated text",
  "enabled": true
}
```

**Response (200):**
```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "text": "Updated text",
  "enabled": true,
  "created_at": "2025-12-31T10:30:00.000000",
  "updated_at": "2025-12-31T10:35:00.000000"
}
```

**Response (404):**
```json
{
  "error": "Message not found"
}
```

---

### Delete Message

**DELETE `/message/<id>`**

Deletes a message.

```bash
curl -X DELETE http://localhost:5000/message/123e4567-e89b-12d3-a456-426614174000
```

**Response (204):** No content (success)

**Response (404):**
```json
{
  "error": "Message not found"
}
```

---

## Project Structure

```
glowback/
├── requirements.txt          # Python dependencies
├── data/                     # Application data
├── src/
│   ├── main.py              # Application entry point
│   ├── server.py            # Flask configuration
│   ├── controllers/          # Endpoints (blueprints)
│   │   ├── health_controller.py
│   │   └── message_controller.py
│   ├── services/            # Business logic
│   │   └── message_service.py
│   └── db/                  # Database layer
│       ├── __init__.py
│       ├── base.py          # SQLAlchemy base configuration
│       ├── helpers.py       # Helper functions
│       ├── init_db.py       # Database initialization
│       ├── session.py       # Session management
│       └── models/          # Data models
│           ├── __init__.py
│           └── message.py
```

## Development

### Linting

To check code quality:

```bash
flake8 src/
```

### Testing

To run tests (when implemented):

```bash
pytest
```

## Environment Variables

Configure the following variables as needed:

- `FLASK_ENV`: `development` or `production` (default: `development`)
- `DATABASE_URL`: Database connection URL (default: local SQLite)

## Troubleshooting

### Error: "No module named 'flask'"

Make sure the virtual environment is activated and dependencies are installed:

```bash
source venv/bin/activate
pip install -r requirements.txt
```

### Error: "Database connection failed"

Verify that the database was initialized correctly:

```bash
python src/db/init_db.py
```

## License

Specify the project license here.

## Contributing

For contributions, please open an issue or a pull request.

## LLM Usage
GPT-4.1 was used to fix lint problems identfied with Flake8, and to get the imports working correctly, also the demonstration on how to implement some methods from the message service. The README.md file itself was mainly created with LLM assistance.
