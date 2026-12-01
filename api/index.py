import os
import sys

# Add backend directory to sys.path
backend_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "backend"))
if backend_dir not in sys.path:
    sys.path.insert(0, backend_dir)

from app.main import app, ensure_db_initialized

# Ensure database schema and seed data exist on serverless cold starts
ensure_db_initialized()
