from fastapi import FastAPI
from .internal import admin
from .routers import users, items

app = FastAPI()

app.include_router(users.router)
app.include_router(items.router)
app.include_router(admin.admin_router, tags=["admin"], prefix="/admin")

@app.get("/")
async def root():
    return {"message" : "test ok"}