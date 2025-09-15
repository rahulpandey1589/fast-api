from presentation.Dtos.Request.createUserRequestDto import CreateUserRequestDto
from domain.user import User
from infrastructure.user_repository import UserRepository
from sqlalchemy.orm import Session
from infrastructure.entities.userEntity import UserEntity


class UserService:
    def __init__(self, userRepository: UserRepository):
        self.userRepository = userRepository

    async def createUser(self, db: Session, request: CreateUserRequestDto) -> User:
        user_entity = UserEntity(name=request.name, email=request.email)
        return await self.userRepository.create_user(db,user_entity)

    async def listUsers(self, db: Session) -> list[User]:
        return  await self.userRepository.list_all(db)
    
    async def getUserById(self, db: Session, id: int) -> User | None:
        return await self.userRepository.get_by_id(db, id)

