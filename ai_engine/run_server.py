"""
Alternative server runner
Run this from the project root: python ai_engine/run_server.py
"""

import sys
from pathlib import Path

# Add ai_engine to path
ai_engine_dir = Path(__file__).parent
sys.path.insert(0, str(ai_engine_dir))

# Now import and run the server
from api_server import app
import uvicorn

if __name__ == "__main__":
    import os
    port = int(os.getenv("PORT", 8000))
    print(f"Starting AI Orchestration Engine API Server on port {port}...")
    print(f"Server will be available at http://localhost:{port}")
    uvicorn.run(app, host="0.0.0.0", port=port)

