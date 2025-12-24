from fastapi import FastAPI
from contextlib import asynccontextmanager

from .routers import user_router, comment_router
from .db.session import create_all_tables


# Decorator to manage fastapi app event (start up or shutdown)
@asynccontextmanager
async def lifespan(app: FastAPI): # the function takes a fastapi params
    # all instructions before yield, run on startup
    create_all_tables()
    print("app start!")

    yield 
    # all instructions after yield, run on shutdown




# create fastapi instance and pass the function created above to the lifespan attribut
app = FastAPI(lifespan=lifespan)

app.include_router(user_router.user_router)
app.include_router(comment_router.comment_router)


@app.get("/")
async def home():
    return {"msg"  : " welcome to my api, i served here /comment and /user. you can create and access them; NB: only '/comment' can be deleted. thanks!! "}