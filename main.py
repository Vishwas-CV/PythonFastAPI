from typing import Optional
from fastapi import FastAPI
from pydantic import BaseModel
import uvicorn

app = FastAPI()

@app.get("/greet")
def greet():
    return "Hello Vishwas"

@app.get("/greet/{id}")
def greet(id: int):
    return "Hello Vishwas " + str(id)

#queryparameter
@app.get("/greeting")
def greet(limit: int):
    return {"message": f"Hello Vishwas {limit}"}

@app.get("/greetings")
def greet(limit: int, published: bool):
    if published:
        return {"message": f"Hello Vishwas is published {limit}"}
    else:
        return {"message": f"Hello Vishwas is Unpublished {limit}"}
    
@app.get("/greetingOptional")
def greet(limit: int, sort: Optional[int] = None):
    return {"message": f"Hello Vishwas {limit}"}

#postTheGreet
class Greet(BaseModel):
    title: str
    body: str

@app.post('/greet')
def greet(greet: Greet):
    return greet.title


#changeport
# if __init__ == "__main__":
#     uvicorn.run(app, host ='127.0.0.1', port = 9000)

