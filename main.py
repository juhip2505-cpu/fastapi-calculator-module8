import logging

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pydantic import BaseModel

from app.operations import add, subtract, multiply, divide


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)

app = FastAPI(title="FastAPI Calculator")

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