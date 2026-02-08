from pydantic import BaseModel
from fastapi import FastAPI

app = FastAPI()

class Item(BaseModel):
    Title: str

@app.post("/index")
def index():
    return {"Hello": "World"}

@app.get("/retrieve")
def retrieve():
    return {"Hello": "World"}

def main():
  pass

if __name__ == "__main__":
  main()