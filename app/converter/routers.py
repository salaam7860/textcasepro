from typing import List
from fastapi import APIRouter, Depends

from app.converter.schemas import APIKeyOut, CreditBalance, CreditRequestOut, CreditResquestCreate
from app.db.config import SessionDep
from app.account.models import User
from app.converter.services import approve_credit_request, generate_user_api_key, get_credit_request_list, get_or_create_user_credits, get_user_api_key, submit_credit_request
from app.account.dependencies import get_current_user, require_admin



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

@router.get("/credit-requests", response_model=List[CreditRequestOut])
async def get_credit_req_lists(session: SessionDep, user: User=Depends(require_admin)):
    return await get_credit_request_list(session, user)

@router.post("/buy-credit", response_model=CreditRequestOut)
async def buy_credits(session: SessionDep, data: CreditResquestCreate, user: User=Depends(get_current_user)):
    req = await submit_credit_request(session, user, data.credits_requested)
    return req

@router.post("/approve-credit", response_model=CreditRequestOut)
async def approvecredit(session: SessionDep, request_id: int, user: User=Depends(require_admin)):
    return await approve_credit_request(session, request_id)
    