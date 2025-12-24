from fastapi import APIRouter

admin_router = APIRouter()


@admin_router.get("/")
async def admin_page():
    return {"details" : "admin page"}