from fastapi import FastAPI, Query, Response, File, UploadFile, Form
from fastapi.responses import JSONResponse, RedirectResponse, HTMLResponse
from typing import Annotated

app = FastAPI()

@app.get("/")
async def home():
    content = """
<body>
    <form action="/uploadfiles/" enctype="multipart/form-data" method="post">
        <input name = "username" type="text">
        <input name="uploadfile" type="file">
        <input type="submit">
    </form>
</body>
    """
    return HTMLResponse(content=content)

# --------------------------- Different types of response -----------------------------
@app.get("/goto/")
async def go_to_page(query: Annotated[str, Query(alias="q")] = None) -> Response:
    if query:
        return RedirectResponse("https://www.google.com")
    return JSONResponse({"message" : "you decided to stay"})


# --------------------------- File handling --------------------------------------------

@app.post("/uploadfiles/")
async def upload_files(username : Annotated[str, Form()] , uploadfile: Annotated[UploadFile, File()]): # ici on travaille sur des fihiers concrets
    return {"file name": uploadfile.filename,
            "user name": username}


                # il est préférable de travailler avec UploadFile(), car il génère un fichier "file" en python
                        # contrairement à Bytes() qui est juste un type de bytes

# -------------------------