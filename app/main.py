from fastapi import FastAPI
from dependencies.depends import router

app = FastAPI()
app.include_router(router)

@app.get("/")
async def root():
    return "Hello World!"