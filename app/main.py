from fastapi import FastAPI, APIRouter
from fastapi.middleware.cors import CORSMiddleware
from db_connection import init_db

# import router
from routes import users

app = FastAPI()

@app.on_event("startup")
def startup():
    init_db()

origins = [
    "http://localhost:3000",  # por ejemplo, si usas React
    "http://127.0.0.1:5500",  # si usas HTML desde Live Server en VSCode
    # Puedes agregar otros dominios aquí
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,            # permite solo estos orígenes
    allow_credentials=True,
    allow_methods=["*"],              # permite todos los métodos: GET, POST, etc.
    allow_headers=["*"],              # permite cualquier encabezado
)

app.include_router(users.routes)