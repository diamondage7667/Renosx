import os
import sys
from pathlib import Path
from fastapi.middleware.cors import CORSMiddleware

# Add the parent directory to the Python path
sys.path.append(str(Path(__file__).parent.parent))

# Import the FastAPI app from ui_server
from ui_server import app

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with your frontend URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# This is the entry point that Vercel will use
def handler(event, context):
    from mangum import Mangum
    handler = Mangum(
        app,
        lifespan="off",  # Disable lifespan events in serverless
        api_gateway_base_path="/api"  # Base path for API Gateway
    )
    return handler(event, context)
