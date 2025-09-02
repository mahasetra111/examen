from fastapi import FastAPI

app = FastAPI()

@app.get("/mahasetra")
def ping():
    return "pong"
