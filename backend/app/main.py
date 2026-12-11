from fastapi import FastAPI

from app.database import Base, engine
from app.models.product import Product
from app.routers.products import router as product_router
from app.models.user import User
from app.routers.auth import router as auth_router
from app.models.cart import Cart, CartItem
from app.routers.cart import router as cart_router
from app.models.order import Order, OrderItem
from app.routers.orders import router as orders_router
from fastapi.middleware.cors import CORSMiddleware

Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="MiniShop API"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(product_router)

app.include_router(auth_router)
app.include_router(cart_router)
app.include_router(orders_router)


@app.get("/")
def home():

    return {
        "message": "MiniShop API is running"
    }