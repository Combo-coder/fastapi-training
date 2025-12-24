from typing import Annotated
from fastapi import FastAPI, Depends
from sqlmodel import SQLModel, Session ,create_engine, Field, select

app = FastAPI()


# Déclaration des objets (tables) à créer dans la db
class Hero(SQLModel, table=True):
    id : Annotated[int, Field(primary_key=True)]
    name : Annotated[str, Field(index=True)]
    age : Annotated[int, Field(index=True)]



# créer le moteur(engine) de liaison à notre base de données
sqlite_file_name = "database.db"
sqlite_url = f"sqlite:///{sqlite_file_name}" # lien vers la bd

engine = create_engine(sqlite_url, connect_args={"check_same_thread" : False}) 
# SQlmodel ne crée pas les bd, il crée juste un lien vers la bd.elles doivent exister avant d'être linké, 
                                                        # sauf pour SQLITE qui crée le fichier s'il n'existe pas encore

#NB: toutes les fonctions / actions
                # qui doivent s'éxécuter dans la base de données doivent passer par "engine", car c'est le lien vers la bd)


@app.on_event("startup")
def startup():
    # Création des tables dans la base de données (toutes les class qui héritent de SQLModel avec l'option Table=True)
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as sess:
        yield sess




@app.get("/")
async def home():
    return {"message" : "hello world"}


@app.post("/hero/")
async def create_hero(hero: Hero, session: Annotated[Session, Depends(get_session)]):
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return {"message" : f"hero {hero.name} created"} 

@app.get("/hero/{hero_id}")
async def get_hero(hero_id: int, session : Annotated[Session, Depends(get_session)]):
    hero = session.get(Hero, hero_id)
    if hero :
        return {"found" : hero.name}
    return {"not found" : "try another hero id"}


@app.get("/del/hero/{hero_id}")
async def del_hero(hero_id: int, db: Annotated[Session, Depends(get_session)]):
    hero = db.get(Hero, hero_id)
    if hero:
        db.delete(hero)
        db.commit()
        heroes_left = db.exec(select(Hero).offset(0).limit(100)).all()
        return {"heroes left" : heroes_left}
    
    return {"error" : "hero to delete not found"}