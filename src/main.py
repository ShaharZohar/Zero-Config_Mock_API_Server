from fastapi import FastAPI, Request
from pathlib import Path
import yaml
from .utils.file_handler import load_json_file
from .utils.http_server import start_http_server

app = FastAPI()

# Load configuration from YAML file
config_path = Path('src/config/mock_api_config.yaml')
with config_path.open('r') as f:
    config = yaml.safe_load(f)

@app.middleware("http")
async def add_latency(request: Request, call_next):
    # Apply latency multiplier if specified in the headers
    latency_multiplier = request.headers.get('X-Latency-Multiplier', 1)
    response = await call_next(request)
    response.headers['X-Response-Time'] = str(int(response.headers['X-Response-Time']) * int(latency_multiplier))
    return response

@app.get("/{path:path}")
async def read_file(path: str):
    file_path = Path('src/api/v1/') / path
    if file_path.exists():
        return load_json_file(file_path)
    else:
        return {"error": "File not found"}

if __name__ == "__main__":
    start_http_server(app, port=8000)