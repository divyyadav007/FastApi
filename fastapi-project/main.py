from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message":"My first api is working"}

@app.get("/about")
def about():
    return {
        "project":"load risk model",
        "version":"1.0.4"
    }