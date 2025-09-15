from pydantic import BaseModel

from domain.user import User

class UserDto(BaseModel):
    id: int
    name: str
    email: str



def MapToUserDto(user:User) -> UserDto:
    return UserDto(
        id=user.id,
        name=user.name,
        email=user.email
    )