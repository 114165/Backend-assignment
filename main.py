from fastapi import FastAPI

app = FastAPI(
    title=" Backend Assignment",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to my Backend API!",
        "status": "success"
    }


@app.get("/about")
def about():
    return {
        "name": "Laiba Aslam",
        "course": "BS Computer Science",
        "project": " Backend Assignment"
    }