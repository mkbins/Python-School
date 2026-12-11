from fastapi import FastAPI

# Launch server: uvicorn main:app --reload
app = FastAPI()


@app.get("/")
async def root():
    return {"msg": "Hello world!"}
