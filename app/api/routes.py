from fastapi import APIRouter
from pydantic import BaseModel

from app.services.addition import add_numbers

router = APIRouter()


class AdditionRequest(BaseModel):
    a: float
    b: float


class AdditionResponse(BaseModel):
    result: float


@router.post("/add", response_model=AdditionResponse)
def add(request: AdditionRequest) -> AdditionResponse:
    return AdditionResponse(result=add_numbers(request.a, request.b))
