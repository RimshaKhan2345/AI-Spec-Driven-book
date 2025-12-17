#!/bin/bash

# Textbook Generation API Startup Script

echo "Starting Textbook Generation API..."

# Check if virtual environment exists, create if not
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python -m venv venv
fi

# Activate virtual environment
source venv/bin/activate

# Install dependencies if requirements.txt is newer than venv
if [ ! -f venv_installed ] || [ requirements.txt -nt venv_installed ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
    touch venv_installed
fi

# Run the application
echo "Starting the application..."
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Deactivate virtual environment when done
deactivate