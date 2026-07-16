import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.init_db import create_tables
from app.models import User
from app.schemas import UserCreate, UserRead
from app.security import hash_password

from app.operations import add, subtract, multiply, divide


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(title="FastAPI Calculator")
create_tables()

templates = Jinja2Templates(directory="templates")


class Numbers(BaseModel):
    a: float
    b: float


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    logger.info("Calculator homepage opened.")
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )


@app.post("/add")
async def add_numbers(numbers: Numbers):
    result = add(numbers.a, numbers.b)
    logger.info("Added %s and %s. Result: %s", numbers.a, numbers.b, result)
    return {"result": result}


@app.post("/subtract")
async def subtract_numbers(numbers: Numbers):
    result = subtract(numbers.a, numbers.b)
    logger.info(
        "Subtracted %s from %s. Result: %s",
        numbers.b,
        numbers.a,
        result
    )
    return {"result": result}


@app.post("/multiply")
async def multiply_numbers(numbers: Numbers):
    result = multiply(numbers.a, numbers.b)
    logger.info(
        "Multiplied %s and %s. Result: %s",
        numbers.a,
        numbers.b,
        result
    )
    return {"result": result}


@app.post("/divide")
async def divide_numbers(numbers: Numbers):
    try:
        result = divide(numbers.a, numbers.b)
        logger.info(
            "Divided %s by %s. Result: %s",
            numbers.a,
            numbers.b,
            result
        )
        return {"result": result}
    except ValueError as error:
        logger.error(
            "Division error for %s divided by %s: %s",
            numbers.a,
            numbers.b,
            error
        )
        raise HTTPException(status_code=400, detail=str(error)) from error
    
@app.post("/users", response_model=UserRead)
def create_user(user: UserCreate):
    db: Session = SessionLocal()

    try:
        existing_user = db.query(User).filter(
            (User.username == user.username) |
            (User.email == user.email)
        ).first()

        if existing_user:
            raise HTTPException(
                status_code=400,
                detail="Username or email already exists.",
            )

        new_user = User(
            username=user.username,
            email=user.email,
            password_hash=hash_password(user.password),
        )

        db.add(new_user)
        db.commit()
        db.refresh(new_user)

        return new_user

    finally:
        db.close()


@app.get("/users", response_model=list[UserRead])
def get_users():
    db: Session = SessionLocal()

    try:
        return db.query(User).all()
    finally:
        db.close()