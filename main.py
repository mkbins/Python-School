from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from routers import products, users

# Launch server: uvicorn main:app --reload
app = FastAPI()

# Include routers
app.include_router(products.router)
app.include_router(users.router)

# Mount static files
app.mount("/static", StaticFiles(directory="static"), name="static")


@app.get("/")
async def root():
    return {"msg": "Hello world!"}
