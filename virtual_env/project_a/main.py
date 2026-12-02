import warnings
from fastapi import FastAPI

app = FastAPI(openapi_prefix="/api")

# fastapi dev project_a/main.py
@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}