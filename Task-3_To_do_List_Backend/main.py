from fastapi import FastAPI

from routers import auth, tasks


app = FastAPI(
    title="To-Do List API",
    version="1.0.0"
)


app.include_router(auth.router)
app.include_router(tasks.router)


@app.get("/")
def home():
    return {"message": "To-Do List API is running"}