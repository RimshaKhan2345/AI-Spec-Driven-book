# Full Deployment Guide - Textbook Generation API

This guide provides instructions for deploying the complete Textbook Generation API with all features enabled.

## Prerequisites

- Docker and Docker Compose (recommended approach)
- OR Python 3.11 (for direct deployment)

## Recommended: Docker Deployment (Full Functionality)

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

### 3. Build and run with Docker Compose
```bash
docker-compose up -d --build
```

### 4. Access the application
- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Health check: http://localhost:8000/health

## Alternative: Direct Deployment with Python 3.11

If Docker is not available, you'll need Python 3.11 for full compatibility.

### 1. Install Python 3.11
You can install Python 3.11 using:
- [pyenv](https://github.com/pyenv/pyenv) (recommended)
- [Anaconda/Miniconda](https://www.anaconda.com/products/distribution)
- Direct installer from [python.org](https://www.python.org/downloads/)

### 2. Create a virtual environment with Python 3.11
```bash
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Set environment variables
```bash
export OPENAI_API_KEY=your_openai_api_key_here
export DATABASE_URL=sqlite:///./textbook_generation.db
```

### 5. Run the application
```bash
uvicorn src.main:app --host 0.0.0.0 --port 8000
```

## Windows-specific Installation Notes

If you're on Windows and having dependency issues:

### Install Visual C++ Build Tools
Some packages require compilation tools:
1. Download and install "Microsoft C++ Build Tools" from Microsoft
2. Or install Visual Studio Community with C++ development tools

### For WeasyPrint on Windows
WeasyPrint requires additional system dependencies:
1. Install GTK 3 for Windows from https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer
2. Add GTK to your PATH environment variable

## Troubleshooting

### Common Issues:

1. **Python version incompatibility**: If you encounter SQLAlchemy or Pydantic errors, ensure you're using Python 3.11 or 3.12 (not 3.13 which has known compatibility issues with some packages)

2. **WeasyPrint installation fails**: This package requires system libraries. On Windows, install GTK as mentioned above. On Linux, install the required packages:
   - Ubuntu/Debian: `sudo apt-get install build-essential libpango-1.0-0 libharfbuzz0b libpangoft2-1.0-0 libpangocairo-1.0-0 libgdk-pixbuf2.0-0 libcairo-gobject2 libpoppler-glib8 librsvg2-2`
   - CentOS/RHEL: `sudo yum install gcc gcc-c++ pango harfbuzz pango-devel harfbuzz-devel`

3. **Rust compilation errors**: Some packages require Rust for compilation. Install from https://rustup.rs/

## API Features Available

Once deployed, the API provides:

### Textbook Generation
- `POST /api/textbooks/` - Create textbooks from topics and learning objectives
- `GET /api/textbooks/{id}` - Retrieve textbook details

### Customization
- `PUT /api/textbooks/{textbook_id}/chapters/{chapter_id}` - Update chapters
- `PUT /api/textbooks/{textbook_id}/chapters/reorder` - Reorder chapters
- `POST /api/textbooks/{textbook_id}/chapters` - Add chapters
- `DELETE /api/textbooks/{textbook_id}/chapters/{chapter_id}` - Remove chapters

### Export
- `GET /api/textbooks/{id}/export?format=pdf` - Export as PDF
- `GET /api/textbooks/{id}/export?format=epub` - Export as ePub
- `GET /api/textbooks/{id}/export?format=html` - Export as HTML

## Production Deployment

For production deployment:

1. Use environment variables for configuration
2. Set up a proper database (PostgreSQL recommended)
3. Configure SSL/TLS
4. Set up a reverse proxy (nginx)
5. Implement proper logging and monitoring
6. Set up backup procedures for the database

### Environment Variables for Production:
```
OPENAI_API_KEY=your_key_here
DATABASE_URL=postgresql://user:password@host:port/dbname
DEBUG=False
ALLOWED_ORIGINS=https://yourdomain.com,https://www.yourdomain.com
```

## Scaling Considerations

- The application can be scaled horizontally behind a load balancer
- Use a shared database for multiple instances
- Consider using Redis for session management and caching
- Implement proper rate limiting for API endpoints