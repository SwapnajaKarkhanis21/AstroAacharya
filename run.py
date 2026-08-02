import uvicorn
from dotenv import load_dotenv

load_dotenv()

if __name__ == "__main__":
    # Local development — single worker with hot-reload.
    # For production use Docker (docker compose up --build).
    uvicorn.run(
        "backend.app.main:app",
        host="127.0.0.1",
        port=8000,
        reload=True,
    )
