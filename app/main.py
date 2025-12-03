from fastapi import FastAPI

import uvicorn

app = FastAPI()


@app.get("/")
async def main_func():
    return "Hello world"


if __name__ == "__main__":
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=False)
