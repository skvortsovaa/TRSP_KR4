from fastapi import APIRouter

from app.exceptions import CustomExceptionA, CustomExceptionB

router = APIRouter(prefix="/exceptions", tags=["custom exceptions"])

_fake_resources = {
    1: {"id": 1, "title": "First test resource"},
    2: {"id": 2, "title": "Second test resource"},
}


@router.get("/check-number/{number}")
def check_number(number: int):
    """Raises CustomExceptionA if the number is negative."""
    if number < 0:
        raise CustomExceptionA("Number must be greater than or equal to zero")
    return {"message": "Number is valid", "number": number}


@router.get("/resources/{resource_id}")
def get_resource(resource_id: int):
    """Raises CustomExceptionB if the resource is absent."""
    resource = _fake_resources.get(resource_id)
    if resource is None:
        raise CustomExceptionB(f"Resource with id={resource_id} was not found")
    return resource
