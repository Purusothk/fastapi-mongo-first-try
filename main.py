from fastapi import FastAPI
from typing import Optional
from pydantic import BaseModel

app = FastAPI()

# Define the Pydantic model first
class Blog(BaseModel):
    title: str
    body: str
    published: Optional[bool] = None
    tags: list[str] = []



# GET /blog with query parameters
@app.get("/blog")
def index(limit: int = 10, published: bool = True, sort: Optional[str] = None):
    if published:
        return {"message": f"{limit} published blogs from the database"}
    else:
        return {"message": f"{limit} blogs from the database"}



# GET /blog/unpublished static route
@app.get("/blog/unpublished")
def fctn3():
    return {"data": "all unpublished blogs"}



# GET /blog/{id} dynamic route
@app.get("/blog/{id}")
def fctn1(id: int):
    return {"message": f"Hello, World! Blog ID: {id}"}


# GET /blog/{id}/comments dynamic route
@app.get("/blog/{id}/comments")
def fctn2(id: int):
    return {"data": ["1", "2", id]}



# POST /blog to create a blog with request body
@app.post("/blog")
def create_blog(request: Blog):
    return {"data": "Blog is created, with title:  {request.title}"} 
# we can use request.title to access the title of the blog
