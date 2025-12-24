from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, delete
from fastapi import HTTPException , status

from app.account.models import User
from app.converter.models import UserCredit, APIKey, CreditRequest
from app.converter.utils import generate_api_key

async def generate_user_api_key(session: AsyncSession, user:User):
    await session.execute(delete(APIKey).where(APIKey.user_id == user.id))
    new_key = generate_api_key()
    key = APIKey(
        user_id = user.id,
        key= new_key)
    session.add(key)
    await session.commit()
    await session.refresh(key)
    return new_key


async def get_user_api_key(session: AsyncSession, user: User):
    key_obj = await session.scalar(select(APIKey).where(APIKey.user_id == user.id))
    if not key_obj:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="API key not Found")
    return key_obj.key



async def get_or_create_user_credits(session: AsyncSession, user_id: int):
    credits_obj = await session.scalar(select(UserCredit).where(UserCredit.id ==  user_id))
    if not credits_obj:
        # CREATE USER CREDITS
        credits_obj = UserCredit(user_id= user_id, credits=10)
        session.add(credits_obj)
        await session.commit()
        await session.refresh(credits_obj)
    return credits_obj


    