# Textbook Generation API

This is a web application that allows educators and content creators to generate, customize, and export textbooks using AI technology.

## Features

- **Textbook Generation**: Create textbooks from topics and learning objectives
- **Content Customization**: Modify chapters, sections, and content with AI assistance
- **Multi-Format Export**: Export textbooks in PDF, ePub, and HTML formats
- **Privacy-First**: All data stored locally with no cloud upload unless explicitly requested

## Quick Start

### Prerequisites

- Python 3.11+
- OpenAI API key (for content generation)
- System dependencies for WeasyPrint (for PDF generation)

### Installation

1. Clone the repository
2. Navigate to the backend directory: `cd backend`
3. Set up environment variables:
   ```bash
   export OPENAI_API_KEY=your_openai_api_key_here
   ```
4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Run the application:
   ```bash
   uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
   ```

### Using Docker

1. Set up environment variables in a `.env` file:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
2. Build and run with Docker Compose:
   ```bash
   docker-compose up -d --build
   ```

## API Documentation

Once the application is running, you can access the interactive API documentation at:
- http://localhost:8000/docs

## Architecture

The application follows a service-oriented architecture with clear separation of concerns:

- **Models**: SQLAlchemy models for data persistence
- **Services**: Business logic for textbook generation, customization, and export
- **API**: FastAPI endpoints for HTTP communication
- **Utils**: Logging, error handling, and other utility functions

## Environment Variables

- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `DATABASE_URL`: Database connection string (default: `sqlite:///./textbook_generation.db`)
- `DEBUG`: Enable debug mode (default: `False`)
- `ALLOWED_ORIGINS`: Comma-separated list of allowed origins (default: `*`)

## Deployment

For production deployment instructions, see [DEPLOYMENT.md](DEPLOYMENT.md).

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the terms specified in the main project repository.