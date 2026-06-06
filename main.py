from fastapi import FastAPI
from pydantic import BaseModel, Field
from typing import List

app = FastAPI()

movies=[]

class show_movies(BaseModel):
    movie_title: str
    Genre:str

@app.get("/movies")
def show_all():
    return movies


@app.get("movies/{title}")
def search_movie(title: str):
    for movie in movies:
        if movie.movie_title == title:
            return movie
 
@app.post("/movies")
def add_movie(movie: show_movies):
    movies.append(movie)
    return {"message": "Movie added successfully"}

@app.delete("/movies/{title}")
def delete_movie(title: str):
    for movie in movies:
        if movie.movie_title == title:
            movies.remove(movie)
            return {"message": "Movie is deleted"}



    


