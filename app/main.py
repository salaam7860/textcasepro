from fastapi import FastAPI
from contextlib import asynccontextmanager

from app.db.config import create_tables
from app.account.routers import router as account_router
from app.converter.routers import router as converter_router
#from app.converter.models import UserCredit, APIKey, CreditRequest -------- JUST FOR CREATING A TABLE --------


@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_tables()
    yield


app = FastAPI(lifespan=lifespan)


app.include_router(account_router)
app.include_router(converter_router)