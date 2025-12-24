from fastapi import FastAPI

from fastapi.testclient import TestClient

app = FastAPI()

@app.get("/")
async def home():
    return {"message" : "welcome home"}


client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message" : "welcome home"}
