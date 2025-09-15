from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from infrastructure.entities.userEntity import UserEntity
from domain.user import User

class UserRepository:
    def __init__(self):
        self._userList = []
        
    async def create_user(self, db: AsyncSession, user_entity: UserEntity):
        db.add(user_entity)
        await db.commit()
        await db.refresh(user_entity)
        return User(id=user_entity.id, name=user_entity.name, email=user_entity.email)

    async def list_all(self, db: AsyncSession) -> list[User]:
        result = await db.execute(select(UserEntity).order_by(UserEntity.id))
        user_entities = result.scalars().all()  
        return [User(id=u.id, name=u.name, email=u.email) for u in user_entities]
    
    async def get_by_id(self, db: AsyncSession, id: int) -> User | None:
        result = await db.execute(select(UserEntity).filter(UserEntity.id == id))
        user_entity = result.scalars().first()  
        if user_entity:
            return User(id=user_entity.id, name=user_entity.name, email=user_entity.email)
        return None