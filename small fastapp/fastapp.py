
from typing import Annotated
import random
from fastapi.middleware.cors import CORSMiddleware
from fastapi import Depends, FastAPI, BackgroundTasks ,Query, Path, Body
from pydantic import BaseModel, AfterValidator, Field

# --------------------- Models  ----------------------------------------
class Image(BaseModel):
    url: str
    name: str

class Album(BaseModel):
    id : int
    title : str
    images : list[Image]


class Item(BaseModel):
    id : Annotated[int, Field(ge=1, description="unique item id")]
    name : Annotated[str, Field(description="the item's name")]
    description : Annotated[str, Field(max_length=50 ,description="a little descrption of that item (must be short)")]
    short : Annotated[bool, Field(description="check if the item descriptionis short")]


class User(BaseModel):
    id : int = Field(ge=1, description="unique user id")
    first_name : str = Field(min_length=3)
    last_name : str
    height : float
    image : Annotated[Image, Field(description="user should send two images")]
    is_tall :  Annotated[bool | None, Field(description="check if the user is taller or not")] = None
# ---------------- Data set for test ----------------------------------
data = {
    "isbn-9781529046137": "The Hitchhiker's Guide to the Galaxy",
    "imdb-tt0371724": "The Hitchhiker's Guide to the Galaxy",
    "isbn-9781439512982": "Isaac Asimov: The Complete Stories, Vol. 2",
}


user_data = {
    "user1": User(id=1, first_name="bob", last_name="trez", height=1.85, image=Image(url="www.image1.com", name="my_picture")), 
        "user2": User(id=2, first_name="lebron", last_name="james", height=1.95, image=Image(url="www.image1.com", name="my_picture2")),
            "user3" : User(id=3, first_name="steph", last_name="curry", height=1.82, image=Image(url="www.image1.com", name="my_picture3")),
                "user4" :User(id=4, first_name="alle", last_name="averson", height=1.85, image=Image(url="www.image1.com", name="my_picture4"))
        }




# background task
def notif_after_user_creation(email: str, message: str):
    content = f"notification for {email} : {message}"
    with open ("email sent.txt", mode="w") as email_file:
        email_file.write(content)

# ----------------- Program Start --------------------------------------
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins = [],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"],
)



# ------------ Homme page
@app.get("/")
async def home():
    return { "message" : "welcome home"}





# ---------- User request here --------------
@app.post("/newuser/")
async def create_new_user(user: Annotated[User, Body()], email: Annotated[str, Body()], background_notif: BackgroundTasks):
    if user.height > 4.0 :
        return {"message" : "soyez réaliste"}
    elif user.height >= 1.80:
        user.is_tall = True
        user_data.update({f"user{user.id}": user})
        background_notif.add_task(notif_after_user_creation, email, f"vous avez créé un nouvel utilisateur avec succès")
        return {"message" : "candidature acceptée"}
    print(user_data)
    return {"message": "il faut faire au moins 1.80m pour entrer dans cette équipe"}

@app.get("/user/{id}")
async def get_user(id: Annotated[int, Path(ge=1)]):
    if id-1 < len(list(user_data.keys())):
        key_in_user_data = list(user_data.keys())[id-1]
        user_found = user_data[key_in_user_data]

        if user_found.height > 1.80:
            user_found.is_tall = True

        return {"found: " : user_found}
    return {"message" : "no user found"}






# ---------------------- Item Request here --------
@app.get("/readitem/")
async def read_item(q: Annotated[str | None, Query(min_length=3, max_length=10,)] = None):
    result = {"item_1" : "baloon", "item_2": "wheel", "item_3": "cup", "item_4": "screen"}
    if q:
        result.update( {"new_item": q} )
    return result


# ------------- Action on data set define above -----------------
def verif(mv_data: str) -> str:
    print("here in data valisator")
    if mv_data in data.keys():
        return mv_data
    return random.choice(list(data.keys()))

@app.get("/movie/{movie_id}")
async def get_movie(movie_id: Annotated[int, Path(ge=0, lt=3)]):
    movies = list(data.keys())
    mv_key = movies[movie_id]
    return {mv_key: data[mv_key]}


@app.get("/movietitle/")
async def get_movie_from_title(q: Annotated[str, AfterValidator(verif), Query(alias="movie-title")]):
    return {q : data[q]}

# -------------------- Multiple body parameters -------------------------------------------------
@app.post("/movie/")
async def post_a_movie(item_object : Item, user_object: User):
    print(f"new item added: {item_object.name}")
    print(f"new user added : {user_object.first_name}")
    print(f"user image: {user_object.image.name}")
    return {"message": "all right"}



# --------------------------- Multiple objects in body --------------------------------------------

@app.post("/album/")
async def create_album(album : Album):
    print(f"> {album.images[0].name}")
    print(f"> {album.images[1].name}")
    return [album.images[0].name, album.images[1].name]

