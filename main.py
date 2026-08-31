from random import randint
from typing import Optional
from fastapi import FastAPI,status,HTTPException,Response
from fastapi.background import P
from fastapi.params import Body
from pydantic import BaseModel
from psycopg2.extras import RealDictCursor
import psycopg2
from . import models
from .database import engine,get_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()



class post(BaseModel):
    Title: str
    Content: str
    published: bool = True
    rating: Optional[int] = None


try:
    conn = psycopg2.connect(host="localhost",dbname="FastAPI",user="postgres",password="953723",cursor_factory=RealDictCursor)
    cursor = conn.cursor()
    print("Connection Established") 


except Exception as error:
    print("Connection to Database Failed")
    print("Error:",error)
    raise error



my_post = [{"Title":"Anything","Content":"Apple","id":1},{"Title":"Everything","Content":"Robot","id":3}]


def find_id(id):
    for p in my_post:
        if p["id"]==id:
            return p


def find_index_id(id):
    for i,p in enumerate(my_post):
        if  p["id"]==id:
            return i


@app.get("/")
def root():
    return {"message": "Hello World!!"}


@app.get("/posts")
def get_post():
    cursor.execute("""SELECT * FROM posts """)
    posts = cursor.fetchall()
    return {"Data":posts}


@app.post("/posts",status_code=status.HTTP_201_CREATED)
def create_post(new_post:post):
    cursor.execute("""INSERT INTO posts ("Title","Content","Published") VALUES (%s,%s,%s)RETURNING *""",(new_post.Title,new_post.Content,new_post.published))
    new_Post = cursor.fetchone()
    conn.commit()   
    return {"Post Created":new_Post}


@app.get("/posts/{id}")
def get_post(id:int):
    cursor.execute(""" SELECT * FROM posts WHERE id = %s""",(str(id),))
    post = cursor.fetchone()
    if not post:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail =f"Post of id {id} not found")
    return {f"Here is the post of id {id}":post}


@app.delete("/posts/{id}")
def del_post(id:int):
    cursor.execute("""DELETE FROM posts WHERE id = %s returning *""",(str(id),))
    deleted_post = cursor.fetchone()
    conn.commit()
    if deleted_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post of id {id} not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@app.put("/posts/{id}")
def Update_post(id:int,post:post):
    cursor.execute("""UPDATE posts SET "Title"=%s,"Content"=%s,"Published"=%s WHERE id=%s RETURNING*""",(post.Title,post.Content,post.published,str(id)))
    updated_post =cursor.fetchone()
    conn.commit()
    if updated_post is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail=f"Post of id {id} not found")
    return {"Updated Post": updated_post}

