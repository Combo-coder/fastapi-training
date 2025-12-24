from main import app
from fastapi.testclient import TestClient


client = TestClient(app)


# test for "get/item" method
def test_good_read_main():
    response = client.get("/items/foo", headers={"token" : "coneofsilence"})
    assert response.status_code == 200
    assert response.json() == {"id": "foo", "title": "Foo", "description": "There goes my hero"}
    print("test read main : OK")

def test_read_main_wrong_item():
    response = client.get("/items/blaiz", headers={"token" : "coneofsilence"})
    assert response.status_code == 404
    assert response.json() == {"detail" : "Item not found"}
    print("test read wrong item: OK")

def test_read_main_wrong_token():
    response = client.get("/items/foo", headers={"token" : "wrong token"})
    assert response.status_code == 400
    assert response.json() == {"detail" : "Invalid X-Token header"}
    print("test read item with wrong token: OK")




# test for "/post/item" method
def test_good_create_item():
    response = client.post( "/items/", headers={"x-token" : "coneofsilence"}, json={"id" : "bros", "title" : "Bros", "description" : "this is the new item"} )
    assert response.status_code == 200
    assert response.json() == {"id" : "bros", "title" : "Bros", "description" : "this is the new item"}
    print("test create new item: OK")

def test_create_item_wrong_token():
    response = client.post("/items/", headers={"x-token" : "wrong token"}, json = {"id" : "baaz", "title" : "baaz", "description" : "this is the new item"} )
    assert response.status_code == 400
    assert response.json() == {"detail": "Invalid X-Token header"}
    print("test create item with wrong token: OK")


def test_create_item_already_exist():
    response = client.post("/items/", headers={"x-token": "coneofsilence"}, json={"id": "bar", "title": "Bar", "description": "The bartenders"})
    assert response.status_code == 409
    assert response.json() == {"detail" : "Item already exists"}
    print("test create item already exist id: OK")