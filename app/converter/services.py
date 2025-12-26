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
    credits_obj = await session.scalar(select(UserCredit).where(UserCredit.user_id ==  user_id))
    if not credits_obj:
        # CREATE USER CREDITS
        credits_obj = UserCredit(user_id= user_id, credits=10)
        session.add(credits_obj)
        await session.commit()
        await session.refresh(credits_obj)
    return credits_obj


async def get_credit_request_list(session: AsyncSession, user: User):
    result = await session.scalars(select(CreditRequest).order_by(CreditRequest.created_at.desc()))
    return result.all()

async def submit_credit_request(session: AsyncSession, user: User, credit: int):
    req = CreditRequest(user_id= user.id, credits_requested=credit, status="pending")
    session.add(req)
    await session.commit()
    await session.refresh(req)
    return req

async def approve_credit_request(session: AsyncSession, request_id: int):
    req = await session.get(CreditRequest, request_id)
    if not req:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Request not Found")
    if req.status != "pending":
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Already Processed")
    credits_obj = await get_or_create_user_credits(session, req.user_id)
    credits_obj.credits += req.credits_requested
    req.status = "approved"
    session.add(req)
    await session.commit()
    await session.refresh(req)
    return req