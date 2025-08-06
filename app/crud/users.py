
from sqlalchemy.orm import Session
from schemas.users import UserCreate, UserUpdate, UserLogin
from models.users import User
from utils import get_password_hash, create_access_token, verify_password
from fastapi import HTTPException, status

# Metodo para crear un usuario

def create_user(db: Session, user: UserCreate):
    hashed_password = get_password_hash(user.password)
    db_usuario = User(
        name=user.name,
        last_name=user.last_name,
        email=user.email,
        password=hashed_password
    )
    db.add(db_usuario)
    db.commit() 
    db.refresh(db_usuario)
    return db_usuario

#Metodo para obtener todos los usuarios
def get_users(db: Session):
    if db:
        return db.query(User).all()
    else:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No users found"
        )

# Metodo para obtener un usuario por ID
def get_user_by_id(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    return user

# Metodo para actualizar un usuario
def update_user(db: Session, user_id: int, user: UserUpdate):
    userId  = db.query(User).filter(User.id == user_id).first()
    if not userId:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    if user.name:
        userId.name = user.name
    if user.last_name:
        userId.last_name = user.last_name
    if user.email:
        userId.email = user.email
    if user.password:
        userId.password = get_password_hash(user.password)    
    
    db.commit()
    db.refresh(userId)
    return userId

# Metodo para eliminar un usuario
def delete_user(db: Session, user_id: int):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    db.delete(user)
    db.commit()
    return user

def login_session(db: Session, user: UserLogin):
    # Implement login logic here
    db_user = db.query(User).filter(User.email == user.email).first()

    if not db_user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Usuario no encontrado",
        )
    
    if not verify_password(user.password, db_user.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Contraseña incorrecta",
        )

    # Crear token
    access_token = create_access_token(
        data={"sub": db_user.email}
    )

    return {"access_token": access_token, "token_type": "bearer"}