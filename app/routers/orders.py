from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app import models, schemas

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)
@router.post("/", response_model=schemas.OrderResponse)
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db)
):

    user = db.query(models.User).filter(
        models.User.id == order.user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    new_order = models.Order(
        user_id=order.user_id,
        total=order.total,
        status=order.status
    )

    try:
        db.add(new_order)
        db.commit()
        db.refresh(new_order)

    except Exception:
        db.rollback()

        raise HTTPException(
            status_code=500,
            detail="Order creation failed"
        )

    return new_order
@router.get("/", response_model=list[schemas.OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    orders = db.query(models.Order).all()
    return orders
@router.get("/{order_id}", response_model=schemas.OrderResponse)
def get_order(order_id: int, db: Session = Depends(get_db)):

    order = db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    return order
@router.put("/{order_id}", response_model=schemas.OrderResponse)
def update_order(
    order_id: int,
    order: schemas.OrderCreate,
    db: Session = Depends(get_db)
):

    db_order = db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()

    if not db_order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    db_order.user_id = order.user_id
    db_order.total = order.total
    db_order.status = order.status

    db.commit()
    db.refresh(db_order)

    return db_order
@router.delete("/{order_id}")
def delete_order(order_id: int, db: Session = Depends(get_db)):

    order = db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    db.delete(order)
    db.commit()

    return {
        "message": "Order deleted successfully"
    }
@router.get("/history/{user_id}", response_model=list[schemas.OrderResponse])
def order_history(
    user_id: int,
    db: Session = Depends(get_db)
):

    orders = db.query(models.Order).filter(
        models.Order.user_id == user_id
    ).all()

    if not orders:
        raise HTTPException(
            status_code=404,
            detail="No orders found"
        )

    return orders
@router.put("/cancel/{order_id}", response_model=schemas.OrderResponse)
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    order = db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order not found"
        )

    order.status = "Cancelled"

    db.commit()
    db.refresh(order)

    return order