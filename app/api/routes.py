from fastapi import APIRouter
from pydantic import BaseModel

from app.services.addition import add_numbers
from app.services.multiplication import multiply_numbers
from app.services.subtraction import subtract_numbers

router = APIRouter()


class AdditionRequest(BaseModel):
    a: float
    b: float


class AdditionResponse(BaseModel):
    result: float


@router.post("/add", response_model=AdditionResponse)
def add(request: AdditionRequest) -> AdditionResponse:
    return AdditionResponse(result=add_numbers(request.a, request.b))


class SubtractionRequest(BaseModel):
    a: float
    b: float


class SubtractionResponse(BaseModel):
    result: float


@router.post("/subtract", response_model=SubtractionResponse)
def subtract(request: SubtractionRequest) -> SubtractionResponse:
    return SubtractionResponse(result=subtract_numbers(request.a, request.b))


class MultiplicationRequest(BaseModel):
    a: float
    b: float


class MultiplicationResponse(BaseModel):
    result: float


@router.post("/multiply", response_model=MultiplicationResponse)
def multiply(request: MultiplicationRequest) -> MultiplicationResponse:
    return MultiplicationResponse(result=multiply_numbers(request.a, request.b))
