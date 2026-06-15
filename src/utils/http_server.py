from fastapi import FastAPI
import uvicorn

def start_http_server(app: FastAPI, port: int):
    uvicorn.run(app, host="0.0.0.0", port=port)