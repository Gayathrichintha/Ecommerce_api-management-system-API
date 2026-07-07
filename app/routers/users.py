from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.oauth2 import get_current_user
from app.database import get_db
from app import models, schemas

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# -------------------- GET ALL USERS --------------------

@router.get("/", response_model=list[schemas.UserListResponse])
def get_users(
    skip: int = 0,
    limit: int = 10,
    search: str = "",
    sort_by: str = "id",
    role_id: int | None = None,
    is_deleted: bool | None = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.User)

    if search:
        query = query.filter(models.User.name.contains(search))

    if role_id is not None:
        query = query.filter(models.User.role_id == role_id)

    if is_deleted is not None:
        query = query.filter(models.User.is_deleted == is_deleted)

    if sort_by == "name":
        query = query.order_by(models.User.name)
    elif sort_by == "email":
        query = query.order_by(models.User.email)
    else:
        query = query.order_by(models.User.id)

    users = query.offset(skip).limit(limit).all()

    return users


# -------------------- GET SINGLE USER --------------------

@router.get("/{user_id}", response_model=schemas.UserListResponse)
def get_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# -------------------- SOFT DELETE --------------------

@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.is_deleted = True

    db.commit()

    return {
        "message": "User soft deleted successfully"
    }


# -------------------- RESTORE USER --------------------

@router.put("/restore/{user_id}")
def restore_user(user_id: int, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    user.is_deleted = False

    db.commit()

    return {
        "message": "User restored successfully"
    }
def get_current_admin(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):
    user = db.query(models.User).filter(
        models.User.id == int(current_user["sub"])
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.role_id != 1:
        raise HTTPException(
            status_code=403,
            detail="Admin access required"
        )

    return user