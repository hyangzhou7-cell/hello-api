from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "早安，世界!"}