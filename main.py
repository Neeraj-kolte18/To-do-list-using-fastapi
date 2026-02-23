from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models,schemas
from fastapi import HTTPException
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.drop_all(bind = engine)
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


def get_db():
    db = Session()
    try:
        yield db
    finally:
        db.close()

@app.get("/todos",response_model=list[schemas.Todoresponse])
def get_todos(db: Session = Depends(get_db)):
    return db.query(models.Todo).all()


@app.post("/todos",response_model=schemas.Todoresponse)
def add_todo(todo: schemas.Todocreate ,db: Session = Depends(get_db)):
    new_todo = models.Todo(title=todo.title)
    db.add(new_todo)
    db.commit()
    db.refresh(new_todo)
    return new_todo

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, data: schemas.Todoupdate,db: Session = Depends(get_db)):
      
    todo =db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    if  not todo:
        raise HTTPException(status_code=404,detail=" Todo Not Found")
    
    todo.title = data.title
    db.commit()
    db.refresh(todo)
    return {"message":"Updated"}


@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, db :Session = Depends(get_db)):
    todo = db.query(models.Todo).filter(models.Todo.id == todo_id).first()
    db.delete(todo)
    db.commit()
    return {"message":"Todo deleted"}