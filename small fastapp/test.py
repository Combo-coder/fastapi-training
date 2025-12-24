from fastapi import FastAPI
import uvicorn

app = FastAPI()



@app.get("/")
async def some_calculation():
    a = 55
    b = 120
    c = a * b
    return {"calculation result": c}


if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)