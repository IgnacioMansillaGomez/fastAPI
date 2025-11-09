from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

class Blog(BaseModel):
  title: str
  body: str
  published: Optional[bool] = None


app = FastAPI()



@app.get("/blog")
def getAll(limit: int = 10,published:bool = True,sort:Optional[str] = None):
  if published:
    return {"data": f"{limit} published blogs from the database"}
  else:
    return {"data": f"All {limit} blogs from the database"}

@app.get("/blog/{id}")
def getById(id: int):
  return {"data": {"id": id}}

@app.post("/blog/")
def createBlog(blog: Blog):
  return blog
