from fastapi import APIRouter, Depends

from app.converter.schemas import APIKeyOut, CreditBalance
from app.db.config import SessionDep
from app.account.models import User
from app.converter.services import generate_user_api_key, get_or_create_user_credits, get_user_api_key
from app.account.dependencies import get_current_user



router = APIRouter(prefix="/api/convert", tags=["Converter"])


@router.post("/generate_api_key", response_model=APIKeyOut)
async def generate_api_key_view(session: SessionDep, user: User = Depends(get_current_user)):
    key = await generate_user_api_key(session, user) 
    return {"key": key}

@router.get("/my/api-key", response_model=APIKeyOut)
async def get_api_key_view(session: SessionDep, user: User = Depends(get_current_user)):
    key = await get_user_api_key(session, user)
    return {"key": key}

@router.get("/me/credits", response_model=CreditBalance)
async def get_user_credits(session: SessionDep, user: User = Depends(get_current_user)):
    credits_obj = await get_or_create_user_credits(session, user.id)
    return {"credits": credits_obj.credits}