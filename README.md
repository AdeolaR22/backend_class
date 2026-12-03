# AI-Powered Learning Assistant API

## Overview

The AI-Powered Learning Assistant is a backend application built with **Python, FastAPI and Google's Gemini API**.

The project is designed to help learners understand educational content, practise what they learn, discover learning resources and develop professional skills through AI-powered assistance.

The application exposes multiple API endpoints that allow users to interact with different learning features.

## Project Features

- **AI Chat:** Interact with an AI learning assistant and ask questions.
- **Quiz Generator:** Generate quizzes to test knowledge and understanding.
- **Text Summarization:** Convert lengthy educational content into shorter summaries.
- **Flashcard Generator:** Generate flashcards for revision and memorisation.
- **Reading Assistant:** Explain submitted learning materials in simple language.
- **Resource Recommendations:** Recommend relevant courses, tutorials, books and documentation.
- **Case Study Generator:** Create practical case studies based on course materials.
- **Professional Roadmap Generator:** Generate structured learning roadmaps for people pursuing different professions.

## Technologies Used

- Python
- FastAPI
- Pydantic
- Google Gemini API
- SQLAlchemy
- Python-dotenv
- Uvicorn

## Project Structure

```text
backend_class/
│
├── app/
│   ├── main.py
│   │
│   ├── router/
│   │   ├── chat.py
│   │   ├── quiz.py
│   │   ├── summarize.py
│   │   ├── flashcards.py
│   │   ├── read.py
│   │   ├── resources.py
│   │   ├── study.py
│   │   └── profession.py
│   │
│   ├── services/
│   │   └── ai.py
│   │
│   └── database.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate into the project

```bash
cd backend_class
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file in the project root.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never upload your `.env` file or actual API keys to GitHub.

### 7. Run the application

```bash
uvicorn app.main:app --reload
```

The application will run locally at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI automatically generates interactive API documentation.

**Swagger UI:**

```text
http://127.0.0.1:8000/docs
```

**ReDoc:**

```text
http://127.0.0.1:8000/redoc
```

## API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Welcome endpoint |
| `/about` | GET | Application information |
| `/health` | GET | Check API health |
| `/db-test` | GET | Test database connectivity |
| `/chat` | POST | AI-powered conversations |
| `/quiz` | POST | Generate learning quizzes |
| `/summarize` | POST | Summarize educational content |
| `/flashcards` | POST | Generate learning flashcards |
| `/read` | POST | Explain submitted text |
| `/resources` | POST | Recommend learning resources |
| `/study` | POST | Generate course case studies |
| `/profession` | POST | Generate professional career roadmaps |

*The individual routes are available when their routers are registered in the main application.*

## Example API Request

Example request to the profession endpoint:

```json
{
  "text": "I want to become a professional AI Engineer. I am a complete beginner and want to learn Python, machine learning and AI development.",
  "max_bullets": 5
}
```

Example response structure:

```json
{
  "answer": "Your professional AI engineering roadmap...",
  "model": "Gemini",
  "token_used": 0
}
```

The response above illustrates the expected structure; actual token usage depends on the AI service implementation.

## Security

The project uses environment variables to protect sensitive configuration.

Important security practices:

- Store API keys in `.env`.
- Add `.env` to `.gitignore`.
- Never commit actual API keys.
- Use `.env.example` to document required environment variables.
- Rotate credentials if they are accidentally exposed.

## Learning Objectives

This project provides practical experience in:

1. Understanding backend development with Python.
2. Building REST APIs using FastAPI.
3. Validating requests with Pydantic.
4. Integrating external AI APIs.
5. Organising backend applications using routers and services.
6. Understanding database integration with SQLAlchemy.
7. Handling API errors and exceptions.
8. Building AI-powered applications.

## Future Improvements

- User registration and authentication.
- JWT-based authentication.
- Persistent learning progress.
- Improved database integration.
- Structured AI responses.
- AI-powered personalised learning plans.
- Automated API testing.
- Deployment to a production environment.

## Author

Developed as a practical backend engineering and AI development learning project.

**Project Status:** In Development

**Primary Goal:** Building practical skills in Python backend development and AI application engineering.



# AI-Powered Learning Assistant API

## 1. Project Overview

The AI-Powered Learning Assistant is a backend application developed using Python, FastAPI and Google's Gemini API.

The project aims to provide an interactive learning platform where users can understand educational materials, practise their knowledge, discover learning resources and develop professional skills through AI-powered assistance.

The application uses FastAPI to expose REST API endpoints, Gemini to generate intelligent responses, and SQLAlchemy with SQLite to manage and store application data.

## 2. Project Objectives

The main objectives are to:

- Build a backend application using FastAPI.
- Integrate Google's Gemini API for AI-powered learning assistance.
- Develop multiple educational features.
- Implement database management using SQLAlchemy and SQLite.
- Understand database models and relationships.
- Store users, conversations and messages.
- Practise backend architecture and API development.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| FastAPI | Backend framework |
| Google Gemini API | AI-powered responses |
| SQLAlchemy | Database ORM |
| SQLite | Database management |
| Pydantic | Request validation and response models |
| Python-dotenv | Environment variable management |
| Uvicorn | ASGI server |

## 4. Application Features

### AI Learning Features

- **AI Chat:** Allows users to ask questions and interact with an AI learning assistant.
- **Quiz Generator:** Generates quizzes to assess learners' knowledge.
- **Text Summarization:** Converts lengthy educational materials into shorter summaries.
- **Flashcard Generator:** Creates flashcards for revision and memorisation.
- **Reading Assistant:** Explains submitted learning materials in simple language.
- **Resource Recommendations:** Recommends relevant courses, books, tutorials and documentation.
- **Case Study Generator:** Creates practical case studies based on submitted course materials.
- **Professional Roadmap Generator:** Generates structured roadmaps to help individuals progress from beginner to professional level in their chosen careers.

### Database Features

The application uses SQLite and SQLAlchemy to manage persistent application data.

The database currently contains three main models:

**1. User Model**

Stores information about registered users.

Fields:
- `id`: Unique user identifier.
- `email`: User's email address.
- `password_hash`: Securely hashed user password.
- `created_at`: Date and time the account was created.

**2. Conversation Model**

Stores conversations belonging to individual users.

Fields:
- `id`: Unique conversation identifier.
- `user_id`: Foreign key referencing the user.
- `title`: Conversation title.
- `created_at`: Conversation creation date.

**3. Message Model**

Stores individual messages belonging to conversations.

Fields:
- `id`: Unique message identifier.
- `conversation_id`: Foreign key referencing the conversation.
- `role`: Identifies the message sender, such as user or assistant.
- `content`: Stores the message content.
- `tokens_used`: Records AI token usage.
- `created_at`: Message creation date.

## 5. Database Architecture

The application uses SQLAlchemy as its Object Relational Mapper (ORM).

SQLAlchemy allows the application to interact with database tables using Python classes and objects rather than writing every database operation manually in SQL.

### Database Relationships

The database uses one-to-many relationships.

- One user can have multiple conversations.
- One conversation can contain multiple messages.
- Each conversation belongs to one user.
- Each message belongs to one conversation.

Relationship structure:

```text
USER
 |
 | One-to-Many
 |
 CONVERSATIONS
 |
 | One-to-Many
 |
 MESSAGES
```

### Database Configuration

The application uses SQLite:

```python
DATABASE_URL = "sqlite:///./app.db"
```

SQLAlchemy creates the database engine using:

```python
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False}
)
```

A session factory is configured using:

```python
SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
```

The `get_db()` dependency provides database sessions to FastAPI endpoints and closes them after use.

### Database Structure

```text
app/
│
├── database.py
│
├── models/
│   ├── __init__.py
│   ├── user.py
│   ├── conversation.py
│   └── message.py
│
└── app.db
```

The SQLite database file is named `app.db`.

## 6. Project Structure

```text
backend_class/
│
├── app/
│   │
│   ├── main.py
│   │
│   ├── router/
│   │   ├── chat.py
│   │   ├── quiz.py
│   │   ├── summarize.py
│   │   ├── flashcards.py
│   │   ├── read.py
│   │   ├── resources.py
│   │   ├── study.py
│   │   └── profession.py
│   │
│   ├── services/
│   │   └── ai.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── user.py
│   │   ├── conversation.py
│   │   └── message.py
│   │
│   └── database.py
│
├── .env
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## 7. Installation and Setup

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate into the project directory

```bash
cd backend_class
```

### Step 3: Create a virtual environment

```bash
python -m venv venv
```

### Step 4: Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Step 5: Install dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Configure environment variables

Create a `.env` file in the project root directory.

Add your Gemini API key:

```env
GEMINI_API_KEY=your_actual_api_key
```

Never upload your actual API key or `.env` file to GitHub.

### Step 7: Run the application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## 8. API Documentation

FastAPI automatically generates interactive API documentation.

**Swagger UI**

```text
http://127.0.0.1:8000/docs
```

**ReDoc**

```text
http://127.0.0.1:8000/redoc
```

## 9. API Endpoints

| Endpoint | Method | Description |
|---|---|---|
| `/` | GET | Welcome endpoint |
| `/about` | GET | Application information |
| `/health` | GET | Check API health |
| `/db-test` | GET | Test database connectivity |
| `/chat` | POST | AI-powered conversations |
| `/quiz` | POST | Generate learning quizzes |
| `/summarize` | POST | Summarize educational content |
| `/flashcards` | POST | Generate flashcards |
| `/read` | POST | Explain learning materials |
| `/resources` | POST | Recommend learning resources |
| `/study` | POST | Generate course case studies |
| `/profession` | POST | Generate professional roadmaps |

The database models are currently defined separately. User registration, persistent conversation storage and message retrieval will be connected through database endpoints as development progresses.

## 10. Environment Variables and Security

The application uses environment variables to protect sensitive configuration.

Security practices:

- Store API keys in `.env`.
- Add `.env` to `.gitignore`.
- Never commit API keys to GitHub.
- Use `.env.example` to document required environment variables.
- Store password hashes instead of plain-text passwords.
- Avoid exposing sensitive user information in API responses.
- Rotate API keys if they are accidentally exposed.

## 11. Learning Objectives

This project provides practical experience in:

1. Python backend development.
2. Building REST APIs using FastAPI.
3. Request and response validation using Pydantic.
4. Integrating external AI services.
5. Working with Gemini API.
6. Database connections using SQLAlchemy.
7. Creating database models and tables.
8. Understanding primary keys and foreign keys.
9. Implementing one-to-many database relationships.
10. Managing database sessions and dependencies.
11. Handling API errors and exceptions.
12. Organising backend applications using routers, services and models.

## 12. Future Improvements

Planned improvements include:

- User registration and authentication.
- Password hashing and verification.
- JWT authentication.
- Creating and managing conversations.
- Saving user and AI messages in SQLite.
- Retrieving previous conversation history.
- Connecting AI chat endpoints to persistent database storage.
- Tracking learning progress.
- Personalised learning recommendations.
- Automated API testing.
- Database migrations using Alembic.
- Production deployment.

## 13. Project Status

**Status:** In Development

**Project Category:** Backend Development / Artificial Intelligence

**Primary Technologies:** Python, FastAPI, Google Gemini API, SQLAlchemy and SQLite.

**Main Goal:** To develop practical backend engineering skills by building an AI-powered educational platform with database integration and multiple learning features.

---

## Author

Developed as a practical learning project to strengthen knowledge of Python backend development, API integration, database management and AI application engineering.