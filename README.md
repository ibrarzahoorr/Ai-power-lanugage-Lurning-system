# AI Powered Language Learning System

A comprehensive, production-ready backend for an AI-powered language learning platform built with FastAPI, PostgreSQL, and OpenAI.

## Features

- **User Authentication**: Secure JWT-based auth with role-based access control (Student/Admin).
- **AI Level Assessment**: Automatically determine user's English level (Beginner, Intermediate, Advanced) using OpenAI.
- **Lessons Module**: Full CRUD for lessons with difficulty filtering.
- **AI Chat Tutor**: Interactive AI tutor that corrects grammar and suggests improvements.
- **AI Quiz Generator**: Dynamically generates multiple-choice questions based on user level.
- **Speaking Practice**: Upload audio files for STT transcription and AI-powered pronunciation feedback.
- **Progress Tracking**: Detailed analytics on quiz scores, speaking performance, and overall level progression.
- **Admin Panel**: Dedicated endpoints for lesson management and user progress monitoring.

## Tech Stack

- **Framework**: FastAPI
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **AI**: OpenAI API (GPT-4o)
- **Speech**: SpeechRecognition (STT), gTTS (TTS)
- **Security**: JWT, Bcrypt

## Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd ai-language-learning-system
   ```

2. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Environment Setup**:
   - Create a `.env` file based on `.env.example`.
   - Update `DATABASE_URL` with your PostgreSQL credentials.
   - Add your `OPENAI_API_KEY`.

5. **Run the application**:
   ```bash
   uvicorn app.main:app --reload
   ```

6. **Access Documentation**:
   - Swagger UI: `http://127.0.0.1:8000/docs`
   - ReDoc: `http://127.0.0.1:8000/redoc`

## Project Structure

```text
app/
├── main.py          # Entry point
├── config.py        # Settings management
├── database.py      # DB connection setup
├── models/          # SQLAlchemy models
├── schemas/         # Pydantic schemas
├── routers/         # API endpoints
├── utils/           # Helper functions (AI, Security, Audio)
└── services/        # Business logic (Internal modules)
```

## API Usage Examples

### Register User
```bash
curl -X POST "http://127.0.0.1:8000/auth/register" \
     -H "Content-Type: application/json" \
     -d '{"name": "John Doe", "email": "john@example.com", "password": "securepassword", "role": "student"}'
```

### Login
```bash
curl -X POST "http://127.0.0.1:8000/auth/login" \
     -H "Content-Type: application/x-www-form-urlencoded" \
     -d "username=john@example.com&password=securepassword"
```

### AI Chat Tutor (Requires Auth)
```bash
curl -X POST "http://127.0.0.1:8000/chat/" \
     -H "Authorization: Bearer <your_token>" \
     -H "Content-Type: application/json" \
     -d '{"message": "I wants to learn English."}'
```

### Generate AI Quiz (Requires Auth)
```bash
curl -X GET "http://127.0.0.1:8000/quiz/generate" \
     -H "Authorization: Bearer <your_token>"
```

### Submit Speaking Practice (Requires Auth)
```bash
curl -X POST "http://127.0.0.1:8000/speaking/upload" \
     -H "Authorization: Bearer <your_token>" \
     -F "file=@path/to/audio_sample.wav"
```

## Security Notice
- Ensure your `SECRET_KEY` is kept private.
- Use HTTPS in production environments.
- Regularly rotate OpenAI API keys.
