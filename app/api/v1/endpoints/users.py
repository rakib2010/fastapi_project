from typing import Annotated, List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status
from app.schemas.user import UserProfileResponse, UserUpdateRequest
from app.core.database import get_db
from depends.auth_depends import require_user_id
from sqlalchemy import select
from app.models.user import User
from models.response import success_response

router = APIRouter()


#============== Make Protected Route =============
#- current_user_id --> Annotated[int, Depends(require_user_id])


@router.get("/", response_model=List[UserProfileResponse])
async def get_users(current_user_id: Annotated[int, Depends(require_user_id)], db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User))
    users = result.scalars().all()
    if not users:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No users found."
        )
    return users


@router.get("/{user_id}", response_model=UserProfileResponse)
async def get_users(user_id: int,current_user_id: Annotated[int, Depends(require_user_id)], db: AsyncSession = Depends(get_db)):
    res = await db.execute(select(User).where(User.id == user_id))
    user = res.scalar_one_or_none()

    if user is not None:
        return UserProfileResponse(
            id=user.id,
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name,
            email=user.email,
            phone=user.phone,
            created_at=user.created_at,
            updated_at=user.updated_at
        )
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")


#Protected Route
@router.get("/profile", response_model=UserProfileResponse)
async def get_user_profile(user_id: Annotated[int, Depends(require_user_id)], db: AsyncSession = Depends(get_db) ):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if user is not None:

        return UserProfileResponse(
            id=user.id,
            username=user.username,
            first_name=user.first_name,
            last_name=user.last_name,
            email=user.email,
            phone=user.phone,
            created_at=user.created_at,
            updated_at=user.updated_at
        )

    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")


@router.post("/edit", response_model=UserProfileResponse)
async def edit_user(
        user_data: UserUpdateRequest,
        current_user_id: Annotated[int, Depends(require_user_id)],
        db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == current_user_id))
    user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    update_data = user_data.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(user, field, value)

    await db.commit()
    await db.refresh(user)

    return UserProfileResponse(
                id=user.id,
                username=user.username,
                first_name=user.first_name,
                last_name=user.last_name,
                email=user.email,
                phone=user.phone,
                created_at=user.created_at,
                updated_at=user.updated_at
            )





@router.delete("/delete/{user_id}")
async def delete_user(
        current_user_id: Annotated[int, Depends(require_user_id)],
        user_id: int,
        db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).where(User.id == user_id))
    user = result.scalar_one_or_none()

    if user is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    await db.delete(user)
    await db.commit()

    return success_response(
        status= "User deleted successfully",
    )

















