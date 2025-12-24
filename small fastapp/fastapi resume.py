"""
Résumé de cours:

	- IMPORT DE FastApi
	


	- CREATION ET INITIALISATION D'APP ( fastapi.FastAPI() )
	


	- DEFINIR LA METHODE(OPERATION) UTILISEE: get, post, put, delete

    

	- DEFINIR LA FONCTION ASSOCIEE ET SES PARAMETRES:
		. donner le type des paramètres pour la conversion et la validation 
			automatique des données
		
		. spécifier grâce à des méthodes précises l'endroit où récupérer les données (pour plus d'efficacité avec l'API):
			//param par défaut ou format json
                * Path() -> donnée dans la route de l'url
                * Body() -> donnée dans le json associé (attributs de modèle pydantic en générale)
                * Query() -> donnée dans l'url, après le "?"
           
            //param depuis http
                * Header() -> donnée dans le header de la requête http
                * Cookie() -> donnée utilisateur venant du front-end

            
            // param depuis formulaire html
                * Form() -> donnée prise depuis un form/input/text en HTML
                * File() -> fichier transmis par form/input/file

                        les objets venant de form/text sont des str

                        les objets venant de form/file sont des UploadFile()




    - CREATION DE MODELE PYDANTIC ( pydantic.BaseModel() ):
        
        . spécifier le type de chaque variable(attribut) 

            * on peut utiliser les type par défaut (int, str, float) 
            * on peut utiliser les types génériques (list, set, dict)
            * on peut utiliser les classes (personalisée ou déja définie)
        
        . chaque instance bénéficie d'une vérif automatique des attributs grâce à la définition des types

        

    - SECURISER L'API ( fastapi.security. ...etc ):
        // Dans l'api on crée des routes publiques et d'autres protégées
        
        . ROUTES PUBLIQUES
            * Accessible à tous
            * pas besoin d'authenficatication

        . ROUTES PROTEGEES
            * accessible uniquement après authentification
            * exige un jeton (token) pour prouver que l'utilisateur s'est authentifié
            * demande la création d'une route "intermédiaire(/login ou /token)" 
                    pour l'authentification et l'acquisition de token
            * on obtient les jetons grâce au module pyJWT
            * on sécurise les données d'authentification(mot de passe) grâce au module passlib

            



    - Les MIDDLEWARES ET CORS ( fastapi.middleware.cors.CORSMiddleware() )
        // autoriser des routes externes à accéder à l'api
        * Spécifier concrètement au navigateur(js) qui à accès à l'app (grâce aux autorisations CORS)
        * en FastApi les autorisations CORS sont transmises à l'appli par Middleware


        


    - BASES DE DONNEES ( sqlmodel.SQLModel() )
        // l'app FASTAPI ne crée pas la base de donnéesss, elle doit être crééeau préalable(grâce aux SGBD)
        * Créer la base de données avec un Système de Gestion de Base de Données(SGBD: Postgresql, MySql, Oracle...)
        * Définir les données (class python) qui seront les tables de la BD
        * Créer le ENGINE pour la liaison entre l'appli et la BD
        * Création (conversions) des class python en Table de la BD 
        * Ouvrir une SESSION pour chaque fonction qui souhaite communiquer avec la bd

        // En FastApi, on crée une dépendance qui va se charger d'ouvrir et fermer les sessions.
                //  Et chaque fonction qui a besoin d'ouvrir une session pour communiquer avec la bd, va juste appeler la dépendance
                        // et verra la session "injectée" à ses paramètres

        NB: toutes les requêtes (Création des tables, Ouverture de session...) doivent passer par Engine

   
    
     
      
    - GESTION DE GROS PROJET AVEC PLUSIEURS MODULEs: ( fastapi.APIRouter() )
        //Il existe qu'un seul appel de la classe FastAPI() par app
        
        * Il faut organiser ses projets de sorte à ce que les routes communes soient gérées par un module python
                (module USER pour les routes de user, module Items pour les routes de item)
                    (Ses modules sont des mini-api de notre application fastapi)

        * Pour la gestion des routes des "mini-api" on utilise la classe APIRouter()
            il existe plusieurs min-api( APIRouter() ) dans un projet, mais une seule API ( FastAPI() ) générale
       
        * Les éléments qui gèrent un truc précis sont aussi à ranger dans un fichier séparé des autres
        (ex: les dépendances, les exceptions, les models, la gestion de la bd ...etc)



    - GESTION DES BACKGROUND TASKS ( fastapi.BackgroundTasks() ):
        // Utiliser pour les tâches(fonctions), qui n'ont rien à voir avec les process de l'appli   
                (envoie de mail, lecture de fichier, écriture des log...etc)
        
        * Import de la classe BackgroundTasks 

        * une BackgroundTask est juste une fonction python (Créer une fonction)
            // un backgroundTask ne peut s'éxécuter car il n'est lié à aucune route
                // donc on le lie à une des routes de l'api grâce à un paramètre

        * Déclaration du paramètre BackgroundTaks dans une route de l'api
            // un backgroundtask est généralement exécuté après l'exécution d'une route de l'api
                (ex: envoie de mail(backgroundtask), après la création d'un nouveau user (route de l'api))
            // donc on place le paramètre de backgroundTasks dans cette route ()
                (ajout d'un nouveau param backgroundtasks, dans la fonction create_user() de l'api)

        * Ajout du backgroundTask(fonction) au param BackgroundTasks
        
        NB :le param BackgroundTasks de la fonction est fourni par fastapi, pas besoin de le passer manuellement,
                et les tasks qui y sont ajoutés sont exécutés automatiquement (non manuellement)


    
    - TESTER SON APPLI ( fastapi.testclient.TestClient() )
        // les tests avec fastapi se base sur le module httpx et utilise la classe TestClient()
        
        * Importer la classe TestClient()

        * Créer une instance en lui passant notre classe app (appli fastapi à tester)

        * Lancer des requêtes sur les méthodes et routes de notre api (stocker les réponses)
        //les fichiers et méthodes de test doivent respecter la convention de nommage de PyTest (commencer par "test_" , ou terminer par _test.py)

        * Tester les réponses (assert + conditions)

        * Exécuter la commande "pytest" dans notre dossier projet -> pytest détectera automatiquement les fichiers et méthode à tester
        """

from fastapi import FastAPI, UploadFile, BackgroundTasks , Form, Path, Body
from fastapi.responses import HTMLResponse
from fastapi.encoders import jsonable_encoder
from typing import Annotated
from datetime import datetime
from pydantic import BaseModel
from sqlmodel import SQLModel

app = FastAPI()


class User(BaseModel):
    username: str
    userpassword : str


class Item(BaseModel):
    id: int
    description : str
    date : datetime

class Album(BaseModel):
    picture : UploadFile
    titre : str
    owner : str


user_data = {
    "user1" : User(username="bob", userpassword="12345"),
    "user2" : User(username="cristiano", userpassword="00000"),
    "user3" : User(username="nicki", userpassword="45678")    
              }

# fnction to execute in background
def write_log(msg : str):
    content = f"new log: {msg}"
    with open("log file.txt", "a") as log:
        log.write(f"\n{content}")


@app.get("/")
async def home():
    content = """
<body>
    <form action="/postitem/" enctype="multipart/form-data" method="post">
        <input name = "id" type="text">
        <input name="description" type="text">
        <input name="date" type="date">
        <input type="submit">
    </form>
</body>
    """
    return HTMLResponse(content=content)

@app.get("/album/")
async def album_page():
    content = """
        <body>
            <form action="/newalbum/" enctype="multipart/form-data" method="post">
                <input name="picture" type="file">
                <input type="submit">
            </form>
        </body>
    
        """
    return HTMLResponse(content=content)

@app.get("/objet/{obj_id}")
async def get_object(obj_id: Annotated[int, Path(ge= 1, lt= 50)]):
    return{"objet":f"n° {obj_id}"}


@app.post("/uploadfile/")
async def upload_file(user: Annotated[User, Form()]):
   print("all went right")


@app.post("/newalbum/")
async def create_album(album: Annotated[Album, Form()]):
    print("file associated")
    return{"new album picture" : album.picture.filename}

@app.post("/postitem/")
async def create_item(item: Annotated[Item, Form()], background_notif: BackgroundTasks):
    actual_time = datetime.now()
    item_jsonable = jsonable_encoder(item)
    new_item = Item(**item_jsonable)
    user_data.update( {f"item{new_item.id}" : new_item })
    background_notif.add_task(write_log, f"new item created successfully at {actual_time.strftime("%m / %d / %Y, %H:%M:%S")}")
    return {"new item update": user_data}




@app.put("/changeuserdata/{user_id}")
async def change_user_data(user_id: Annotated[str, Path()], user: Annotated[User, Body()]):
    if user_id in list(user_data.keys()):
        user_model = user.model_dump(exclude_unset=True)
        user_data[user_id] = user_model
        print("user data changed successfully")
        print(user_data)
        return{"message": "user changed"}
    else:
        return {"message": "user id not found"}



@app.post("/user/{id}")
async def create_user(id : int, user: Annotated[User, Body()], background_notif: BackgroundTasks):
    actuel_time = datetime.now()
    user_data.update({f"user{id}": user})
    background_notif.add_task(write_log, f"new user added to the databases at {actuel_time.strftime("%m / %d / %Y,  %H:%M:%S ")}")
    return {'user created' : user.username}
