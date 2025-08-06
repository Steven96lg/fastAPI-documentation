from fastapi import APIRouter, Depends   
from schemas.users import UserResponse, UserUpdate, UserCreate, UserLogin
from db_connection import get_db
from sqlalchemy.orm import Session
from crud.users import get_users, get_user_by_id, update_user, create_user, delete_user, login_session

routes = APIRouter()

@routes.get("/users", response_model=list[UserResponse])
def list_users(db:Session = Depends(get_db)):
    return get_users(db=db)

@routes.get("/users/{user_id}", response_model=UserResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):
    return get_user_by_id(db=db, user_id=user_id)

@routes.post("/users", response_model=UserResponse)
def created_user(user: UserCreate, db = Depends(get_db)):
    return create_user(user=user, db=db)

@routes.patch("/users/{user_id}", response_model=UserResponse)
def updated_user(user_id: int, user:UserUpdate, db: Session = Depends(get_db)):
    return update_user(db=db, user_id=user_id, user=user)

@routes.delete("/users/{user_id}", response_model=UserResponse)
def deleted_user(user_id: int, db: Session = Depends(get_db)):
   return delete_user(db=db, user_id=user_id)

@routes.post('/login')
def login_user(user: UserLogin, db: Session = Depends(get_db)):
    return login_session(user=user, db=db)