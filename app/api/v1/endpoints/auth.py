from sqlite3 import IntegrityError
from fastapi import APIRouter, Depends, HTTPException, status
from app.core.database import get_db
from app.core.secuirity import verify_password, encode_access_token
from app.models.user import User
from app.schemas.user import UserLoginResponse, UserLoginRequest
from sqlalchemy.ext.asyncio import AsyncSession
from core.secuirity import hash_password
from models.response import error_response, success_response
from schemas.user import UserRegistrationRequest, UserProfileResponse
from sqlalchemy import select

router = APIRouter()




@router.post("/login")
async def login(request: UserLoginRequest, db: AsyncSession = Depends(get_db)):
    email = request.email.lower().strip()
    result = await db.execute(select(User).where(User.email == email))
    user = result.scalar_one_or_none()
    if user is not None and verify_password(request.password.strip(), user.password):
        return success_response(
            status= 'Login successful',
            data= UserLoginResponse(
                access_token=encode_access_token(user.id, user.email)
            ).model_dump()
        )

    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Unauthorized",
        headers={"WWW-Authenticate": "Bearer"},
    )


@router.post("/register")
async def register(request: UserRegistrationRequest, db: AsyncSession = Depends(get_db)):

    new_user = User(
        username=request.username.lower().strip(),
        first_name=request.first_name.strip(),
        last_name=request.last_name.strip(),
        email=request.email.lower().strip(),
        phone=request.phone.strip(),
        password= hash_password(request.password.strip()),
    )

    db.add(new_user)

    try:
        await db.commit()
        await db.refresh(new_user)

    except IntegrityError:
        await db.rollback()
        raise HTTPException(
            status_code=409,
            detail= error_response("Email already registered", status= 'error'),
        )

    return success_response(
        status='User created successfully',
        data=UserProfileResponse(
            id=new_user.id,
            username=new_user.username,
            first_name=new_user.first_name,
            last_name=new_user.last_name,
            email=new_user.email,
            phone=new_user.phone,
            created_at=new_user.created_at,
            updated_at=new_user.updated_at,
        ).model_dump(mode="json"),
    )
















