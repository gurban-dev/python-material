from fastapi import FastAPI

app = FastAPI()

# fastapi dev project_b/main.py
@app.get("/")
def hello_world():
    return {"message": "Hello, World!"}