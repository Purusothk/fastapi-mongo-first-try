from fastapi import FastAPI

app = FastAPI() # instantiation of FastAPI

@app.get("/") # decorator to define a GET endpoint
def index():
    return {"message": "Hello, World!"} # return a JSON responses