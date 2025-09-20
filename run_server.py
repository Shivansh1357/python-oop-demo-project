#!/usr/bin/env python3
"""
Simple script to run the FastAPI server with correct PYTHONPATH.
Usage: python run_server.py
"""
import sys
import os
from pathlib import Path

# Add src to Python path
project_root = Path(__file__).parent
src_path = project_root / "src"
sys.path.insert(0, str(src_path))

if __name__ == "__main__":
    import uvicorn
    from app.main import create_app
    
    app = create_app()
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)
