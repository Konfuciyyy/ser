from typing import Annotated
from fastapi import Depends, FastAPI, HTTPException, Header, status
from fastapi.responses import HTMLResponse
from pydantic import PositiveInt, ValidationError, AfterValidator
from annotated_types import Ge, Lt, MinLen, MaxLen

app = FastAPI()




def name_constrains(min_len:int, max_len:int):
    def _validator(name:str)->str:
        if min_len <= len(name) <= max_len:
            return name
        raise ValueError(
            f"Name should be between {min_len} and {max_len} you write ({len(name)}) simbol"
            )
    return _validator
        

@app.get("/")
def hello():
    return {
        "massage": "hello world",
        "secret": None,
        }

    
@app.get("/items/")
def get_items():
    return {
        "data": [
            {"id": 1, "name":"qwerty"},
            {"id": 2, "name":"foobar"},
            ],
    }


@app.get("/items/{item_id}/")
def get_item_id(
    item_id: Annotated[int, Ge(1), Lt(100_000)],
):
    return {
        "data": {"id": item_id, "name": "abc"}
    }


@app.get("/hello_name/")
def hello_name(
    name: Annotated[str, AfterValidator(name_constrains(3, 50))]
    ):
    return {"massege": f"hello {name}!"}

    
@app.get("/hello_page/", response_class= HTMLResponse)
def hello_page():
    return """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>HTML</title>
</head>
<body>
    <h1>Hello World!</h1>
</body>
</html>
"""


VALID_TOKENS = {
    "Qwert",
    "foobar"
}


def chek_token(token:str)->str:
    if token in VALID_TOKENS:
        return token
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="inva;id token"
        )


@app.get("/secret/")
def get_secret(
    token: Annotated[
        str, 
        Header(alias="secret_token"),
        Depends(chek_token),
        ]
):
    chek_token(token)
       
    return {
        "answer": 42,
        "token": token,
        }