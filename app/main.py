from fastapi import FastAPI
from presentation.userController import router as user_router
from exception import http_exception_handler, validation_exception_handler
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

# logger = get_logger()
app = FastAPI(title="CRUD API with FastAPI")

app.add_exception_handler(StarletteHTTPException, http_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

app.include_router(user_router, prefix="/api/User")



