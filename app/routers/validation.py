from fastapi import APIRouter, status

from app.schemas import ValidationUser, ValidationUserResponse

router = APIRouter(prefix="/validation", tags=["validation"])


@router.post("/users", response_model=ValidationUserResponse, status_code=status.HTTP_201_CREATED)
def create_validated_user(user: ValidationUser):
    return {"message": "User payload is valid", "user": user}
