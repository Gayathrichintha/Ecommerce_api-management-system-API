from fastapi import FastAPI
from app.database import engine
from app import models
from app.oauth2 import get_current_user
from app.routers import auth
from app.routers import products
from app.routers import orders
from app.routers import categories
from app.routers import users
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="E-Commerce API",
    version="1.0.0"
)

app.include_router(auth.router)
app.include_router(products.router)
app.include_router(orders.router)
app.include_router(categories.router)
app.include_router(users.router)
@app.get("/")
def home():
    return {"message": "Welcome to E-Commerce API"}