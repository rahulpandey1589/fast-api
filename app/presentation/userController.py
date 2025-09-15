from fastapi import APIRouter,Depends, HTTPException,status,Request
from presentation.Dtos.Request.createUserRequestDto import CreateUserRequestDto
from application.userService import UserService
from presentation.Dtos.userDto import UserDto, MapToUserDto
from dependencies import get_user_userCase,get_db
from sqlalchemy.orm import Session

router = APIRouter()    

@router.get("/",response_model= list[UserDto], status_code=status.HTTP_200_OK)
async def list_users(userService: UserService = Depends(get_user_userCase),db: Session = Depends(get_db)):
   users = await userService.listUsers(db);
   response =[MapToUserDto(user) for user in users]
   return response


@router.get("/{id}",response_model= UserDto, status_code=status.HTTP_200_OK)
async def get_user(id: int, userService: UserService = Depends(get_user_userCase),db: Session = Depends(get_db)):
      user = await userService.getUserById(db,id)
      if user:
         return MapToUserDto(user)
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")


@router.post("/",response_model= UserDto, status_code=status.HTTP_201_CREATED)
async def create_user(request: CreateUserRequestDto, userService: UserService = Depends(get_user_userCase),db: Session = Depends(get_db)):
      user = await userService.createUser(db,request)
      if user:
         return MapToUserDto(user)
      
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
