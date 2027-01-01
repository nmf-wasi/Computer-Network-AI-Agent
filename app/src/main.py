from fastapi import FastAPI
app=FastAPI()
@app.get("/")
def home():
    return {"Author": "Wasi"}