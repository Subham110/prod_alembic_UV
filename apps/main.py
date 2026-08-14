from fastapi import FastAPI

from apps.api.routes.users import router as users_router

app = FastAPI(
    title="FastApi PostgreSQL API",
    version="1.0.0",
)
app.include_router(users_router)

@app.get("/")
def root():
    return {"message": "Welcome to the FastAPI PostgreSQL API!"}