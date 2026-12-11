from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models.cart import Cart
from app.models.order import Order, OrderItem
from app.models.user import User
from app.services.auth import get_current_user


router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


def get_db():
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()


def order_response(order: Order):
    items = []

    for item in order.items:
        items.append({
            "product_id": item.product_id,
            "product_name": item.product.name,
            "quantity": item.quantity,
            "price": item.price,
            "subtotal": round(item.price * item.quantity, 2)
        })

    return {
        "id": order.id,
        "total_amount": order.total_amount,
        "status": order.status,
        "items": items
    }


@router.post("/")
def create_order(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    cart = db.query(Cart).filter(
        Cart.user_id == current_user.id
    ).first()

    if cart is None or not cart.items:
        raise HTTPException(
            status_code=400,
            detail="Your cart is empty"
        )

    # Validate stock and calculate total before making changes.
    total = 0.0

    for cart_item in cart.items:
        product = cart_item.product

        if cart_item.quantity > product.stock:
            raise HTTPException(
                status_code=400,
                detail=f"Insufficient stock for {product.name}"
            )

        total += product.price * cart_item.quantity

    try:
        order = Order(
            user_id=current_user.id,
            total_amount=round(total, 2),
            status="pending"
        )

        db.add(order)
        db.flush()  # Obtain the new order ID before commit.

        for cart_item in list(cart.items):
            product = cart_item.product

            order_item = OrderItem(
                order_id=order.id,
                product_id=product.id,
                quantity=cart_item.quantity,
                price=product.price
            )

            db.add(order_item)

            # Reserve stock by reducing the available quantity.
            product.stock -= cart_item.quantity

            # Remove the purchased item from the cart.
            db.delete(cart_item)

        db.commit()
        db.refresh(order)

        return order_response(order)

    except Exception:
        db.rollback()
        raise


@router.get("/")
def get_my_orders(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    orders = db.query(Order).filter(
        Order.user_id == current_user.id
    ).order_by(Order.id.desc()).all()

    return [order_response(order) for order in orders]


@router.get("/{order_id}")
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    order = db.query(Order).filter(
        Order.id == order_id,
        Order.user_id == current_user.id
    ).first()

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order_response(order)