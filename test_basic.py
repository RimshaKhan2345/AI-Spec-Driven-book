# Test basic functionality without database dependencies
import sys
from fastapi import FastAPI

# Create a simple app to test FastAPI functionality
app = FastAPI(title="Test API", version="1.0.0")

@app.get("/")
def read_root():
    return {"message": "Textbook Generation API - MVP Running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

print("Basic FastAPI app created successfully")

# Try to run the app using uvicorn
if __name__ == "__main__":
    import uvicorn
    print("Starting server on http://localhost:8000")
    uvicorn.run(app, host="0.0.0.0", port=8000)