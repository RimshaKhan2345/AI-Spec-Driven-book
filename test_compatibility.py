#!/usr/bin/env python3
"""
Test script to verify the compatibility of installed packages
"""

def test_imports():
    print("Testing package imports...")

    try:
        import fastapi
        print(f"✓ FastAPI version: {fastapi.__version__}")
    except Exception as e:
        print(f"✗ FastAPI import failed: {e}")
        return False

    try:
        import sqlalchemy
        print(f"✓ SQLAlchemy version: {sqlalchemy.__version__}")
    except Exception as e:
        print(f"✗ SQLAlchemy import failed: {e}")
        return False

    try:
        import pydantic
        print(f"✓ Pydantic version: {pydantic.__version__}")
    except Exception as e:
        print(f"✗ Pydantic import failed: {e}")
        return False

    try:
        import openai
        print(f"✓ OpenAI version: {openai.__version__}")
    except Exception as e:
        print(f"✗ OpenAI import failed: {e}")
        return False

    try:
        import uvicorn
        print(f"✓ Uvicorn available")
    except Exception as e:
        print(f"✗ Uvicorn import failed: {e}")
        return False

    try:
        import weasyprint
        print(f"✓ WeasyPrint available")
    except Exception as e:
        print(f"⚠ WeasyPrint import failed (this may be OK): {e}")

    try:
        import ebooklib
        print(f"✓ EbookLib available")
    except Exception as e:
        print(f"⚠ EbookLib import failed (this may be OK): {e}")

    print("\nAll core dependencies imported successfully!")
    return True

def test_basic_api():
    print("\nTesting basic API functionality...")
    try:
        from fastapi import FastAPI
        app = FastAPI()

        @app.get("/test")
        def test_endpoint():
            return {"status": "ok"}

        print("✓ Basic FastAPI app created successfully")
        return True
    except Exception as e:
        print(f"✗ Basic API test failed: {e}")
        return False

if __name__ == "__main__":
    print("Textbook Generation API - Compatibility Test")
    print("="*50)

    success = True
    success &= test_imports()
    success &= test_basic_api()

    print("\n" + "="*50)
    if success:
        print("✓ All tests passed! The environment is ready for deployment.")
        print("\nTo run the application:")
        print("  cd backend")
        print("  uvicorn src.main:app --host 0.0.0.0 --port 8000")
    else:
        print("✗ Some tests failed. Please check the errors above.")
        print("\nRecommendation: Use Docker deployment for guaranteed compatibility.")