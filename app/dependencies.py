from infrastructure.user_repository import UserRepository
from application.userService import UserService
from infrastructure.database import AsyncSessionLocal

async def get_user_userCase():
    repo = UserRepository()
    service = UserService(repo)
    return service

async def get_db():
    async with AsyncSessionLocal() as session:
        yield session