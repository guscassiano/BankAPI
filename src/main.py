from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from src.controllers import account, auth, transaction
from src.database import database
from src.expections import AccountNotFoundError, BusinessError


@asynccontextmanager
async def lifespan(app: FastAPI):
    await database.connect()
    yield
    await database.disconnect()


tags_metadata = [
    {
        "name": "Account",
        "description": "Operations to create and get accounts.",
    },
    {
        "name": "Auth",
        "description": "Operations to authentication.",
    },
    {
        "name": "Transaction",
        "description": "Operations to make transactions.",
    },
]

app = FastAPI(
    title="BankAPI",
    version="1.0.0",
    description="""
Blog API to help you create a personal blog.💸

## Account

* **Create account**
* **List accounts**
* **Read account transactions by ID**

## Transaction

* **Create transactions**

""",
    summary="Microsservice to maintain withdrawal and deposit operations from current account.",
    openapi_tags=tags_metadata,
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(account.router, tags=["Account"])
app.include_router(auth.router, tags=["Auth"])
app.include_router(transaction.router, tags=["Transaction"])


@app.exception_handler(AccountNotFoundError)
async def account_not_found_exception_handler(
    request: Request, exc: AccountNotFoundError
):
    return JSONResponse(status_code=exc.status_code, content={"detail": exc.message})


@app.exception_handler(BusinessError)
async def business_error_handler(request: Request, exc: BusinessError):
    return JSONResponse(
        status_code=exc.status_code, content={"detail": str(exc.message)}
    )
