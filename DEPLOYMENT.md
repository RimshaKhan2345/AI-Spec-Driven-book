# Textbook Generation API - Deployment Guide

## Overview
This guide provides instructions for deploying the Textbook Generation API in various environments.

## Prerequisites

- Docker and Docker Compose
- An OpenAI API key (for content generation)
- At least 2GB of RAM available

## Quick Deployment with Docker Compose

### 1. Clone the repository
```bash
git clone <repository-url>
cd <repository-name>/backend
```

### 2. Set up environment variables
Create a `.env` file in the backend directory:
```bash
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Build and run the application
```bash
docker-compose up -d --build
```

### 4. Access the application
- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Manual Deployment

### 1. Install Python dependencies
```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

> **Note**: On some systems, you may need to install additional system dependencies for WeasyPrint:
> - Ubuntu/Debian: `sudo apt-get install build-essential libpango-1.0-0 libharfbuzz0b libpangoft2-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libcairo-gobject2 libpoppler-glib8 librsvg2-2`
> - CentOS/RHEL: `sudo yum install gcc gcc-c++ pango harfbuzz pango-devel harfbuzz-devel`
> - macOS: `brew install pango harfbuzz`

### 2. Set environment variables
```bash
export OPENAI_API_KEY=your_openai_api_key_here
export DATABASE_URL=sqlite:///./textbook_generation.db
```

### 3. Run the application
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Production Deployment Recommendations

### Environment Variables
Set these environment variables for production:
- `OPENAI_API_KEY`: Your OpenAI API key
- `DATABASE_URL`: Database connection string (default: SQLite)
- `DEBUG`: Set to `False` for production (default: `False`)
- `ALLOWED_ORIGINS`: Comma-separated list of allowed origins (default: "*")

### Security Considerations
- Use HTTPS in production
- Restrict allowed origins using the `ALLOWED_ORIGINS` environment variable
- Store API keys securely using environment variables or a secrets manager
- Implement rate limiting for API endpoints

### Scaling
The application can be scaled horizontally by running multiple instances behind a load balancer.

## API Endpoints

### Textbook Generation
- `POST /api/textbooks/` - Create a new textbook
- `GET /api/textbooks/{id}` - Get textbook details
- `PUT /api/textbooks/{id}/generate` - Generate content for existing textbook

### Customization
- `PUT /api/textbooks/{textbook_id}/chapters/{chapter_id}` - Update chapter
- `PUT /api/textbooks/{textbook_id}/chapters/{chapter_id}/content/ai` - AI update chapter
- `PUT /api/textbooks/{textbook_id}/chapters/reorder` - Reorder chapters
- `POST /api/textbooks/{textbook_id}/chapters` - Add chapter
- `DELETE /api/textbooks/{textbook_id}/chapters/{chapter_id}` - Remove chapter

### Export
- `GET /api/textbooks/{id}/export?format=pdf` - Export in PDF format
- `GET /api/textbooks/{id}/export?format=epub` - Export in ePub format
- `GET /api/textbooks/{id}/export?format=html` - Export in HTML format
- `GET /api/textbooks/{id}/export/single-page` - Export as single-page HTML

## Health Checks

The application provides a health check endpoint at `/health` that returns:
```json
{
  "status": "healthy"
}
```

## Monitoring and Logging

- Application logs are written to `textbook_generation.log` in the application directory
- Structured logging is used for better analysis
- Monitor the log file for errors and performance issues

## Troubleshooting

### Common Issues
1. **WeasyPrint dependencies**: If you encounter issues with PDF generation, ensure the required system libraries are installed.
2. **Database permissions**: Make sure the application has write permissions to the database file.
3. **API key errors**: Verify that your OpenAI API key is valid and has sufficient quota.

### Debugging
- Check application logs in `textbook_generation.log`
- Use the `/health` endpoint to verify basic connectivity
- Test with the interactive API documentation at `/docs`

## Updating the Application

To update to a new version:
1. Pull the latest code
2. If using Docker: `docker-compose down && docker-compose up -d --build`
3. If running manually: Update dependencies and restart the application