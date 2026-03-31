from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "FastAPI deployed on Azure!"}

@app.get("/hello")
def hello():
    return {"message": "Hello from Azure"}