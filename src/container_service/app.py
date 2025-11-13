from fastapi import FastAPI
from .routers import container, resource

app = FastAPI()

app.include_router(container.router)
app.include_router(resource.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Container Service API"}
