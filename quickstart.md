# Quickstart Guide: Textbook Generation

## Getting Started

This guide will help you set up and start using the textbook generation system.

### Prerequisites

- Python 3.11 or higher
- pip package manager
- An API key for your chosen LLM service (OpenAI, Anthropic, etc.)
- Git for version control

### Installation

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd <repository-name>
   ```

2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Set up environment variables:
   ```bash
   cp .env.example .env
   # Edit .env to include your API keys and other configuration
   ```

### Configuration

1. Set your LLM API key in the `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   # OR for Anthropic:
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```

2. Configure database settings (SQLite by default, no additional setup required)

### Running the Application

1. Start the backend server:
   ```bash
   cd backend
   uvicorn src.main:app --reload --port 8000
   ```

2. The API will be available at `http://localhost:8000`

### Basic Usage

1. **Create a new textbook**:
   ```bash
   curl -X POST http://localhost:8000/api/textbooks/ \
     -H "Content-Type: application/json" \
     -d '{
       "title": "Introduction to Computer Science",
       "topics": ["Algorithms", "Data Structures", "Programming Fundamentals"],
       "learning_objectives": ["Understand basic algorithms", "Learn data structure concepts"],
       "target_audience": "undergraduate"
     }'
   ```

2. **Check generation status**:
   ```bash
   curl http://localhost:8000/api/textbooks/{textbook_id}
   ```

3. **Export textbook**:
   ```bash
   curl http://localhost:8000/api/textbooks/{textbook_id}/export?format=pdf
   ```

### Development

1. Run tests:
   ```bash
   pytest
   ```

2. Run specific test suite:
   ```bash
   pytest tests/unit/
   pytest tests/integration/
   ```

3. Format code:
   ```bash
   black .
   ```

### API Endpoints

- `POST /api/textbooks/` - Create a new textbook
- `GET /api/textbooks/{id}` - Get textbook details
- `PUT /api/textbooks/{id}/customize` - Customize textbook content
- `GET /api/textbooks/{id}/export` - Export textbook in specified format
- `GET /api/textbooks/{id}/chapters` - Get chapters of a textbook
- `PUT /api/textbooks/{id}/chapters/{chapter_id}` - Update a specific chapter

For full API documentation, visit `http://localhost:8000/docs` when the server is running.