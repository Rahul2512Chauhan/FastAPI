from fastapi import FastAPI

app = FastAPI()

@app.get('/')
def index():
    return {"message": "Hello, FastAPI!"}

@app.get('/about')
def about():
    return { "about": "This is about page of mine"}