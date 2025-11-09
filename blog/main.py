from fastapi import FastAPI
from typing import Optional
from blog.schemas import Blog

app = FastAPI()


@app.post("/blog/")
def createBlog(request_body: Blog):
  return {'title': request_body.title, 'body': request_body.body}