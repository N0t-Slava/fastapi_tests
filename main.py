# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel

# import uvicorn

# app = FastAPI()

# books = [
#     {
#         "id": 1,
#         "title": "Асинхронность",
#         "author": "Мэттью",
#     },
#     {
#         "id": 2,
#         "title": "Python",
#         "author": "Жак",
#     },
# ]

# @app.get("/books", tags=["Книги"], summary="Получить все книги")
# def read_books():
#     return books

# @app.get("/books/{book_id}", tags=["Книги"], summary="Получить одну книгу")
# def get_book(book_id: int):
#     for book in books:
#         if book["id"] == book_id:
#             return book
#         raise HTTPException(status_code=404, detail="book not found")

# class NewBook(BaseModel):
#     title:str 
#     author:str

# @app.post("/books")
# def create_book(new_book: NewBook):
#     books.append({
#         "id": len(books) + 1,
#         "title": new_book.title,
#         "author": new_book.author,
#     })
#     return {"success": True, "message": "book successfully added"}


# from fastapi import FastAPI
# from pydantic import BaseModel, Field, EmailStr, ConfigDict

# app = FastAPI()

# data = {
#     "email": "abc@mail.ru",
#     "bio": "ds",
#     "age": 12,
# }

# data_wo_age = {
#     "email": "abs@mail.ru",
#     "bio": "aw",
# }

# class UserSchema(BaseModel):
#     email: EmailStr
#     bio: str | None = Field(max_length=2)

#     model_config = ConfigDict(extra="forbid")

# users = []

# @app.post("/users")
# def add_user(user: UserSchema):
#     users.append(user)
#     return{"ok": True, "msg": "юзер добавлен"}

# @app.get("/users")
# def get_users() -> list[UserSchema]:
#     return users

# class UserAgeSchema(UserSchema):
#     age: int = Field(ge=0, le=130)


# user = UserSchema(**data_wo_age)
# user2 = UserAgeSchema(**data)
# print(repr(user))



# if __name__ == "__main__":
#     uvicorn.run("main:app", reload=True)

# from fastapi import FastAPI, Depends
# from typing import Annotated
# from pydantic import BaseModel

# from sqlalchemy import select
# from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
# from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

# app = FastAPI()

# engine = create_async_engine('sqlite+aiosqlite:///books.db')

# new_session = async_sessionmaker(engine, expire_on_commit=False)

# async def get_session():
#     async with new_session() as session:
#         yield session

# SessionDep = Annotated[AsyncSession, Depends(get_session)]

# class Base(DeclarativeBase):
#     pass

# class BookModel(Base):
#     __tablename__ = "books"

#     id: Mapped[int] = mapped_column(primary_key=True)
#     title: Mapped[str]
#     author: Mapped[str]

# @app.post("/setup_database")
# async def setup_database():
#     async with engine.begin() as conn:
#         await conn.run_sync(Base.metadata.create_all)
#         await conn.run_sync(Base.metadata.drop_all)

# class BookAddSchema(BaseModel):
#     title: str
#     author: str

# class BookSchema(BookAddSchema):
#     id: int

# @app.post("/books")
# async def add_book(data: BookAddSchema, session: SessionDep):
#     new_book = BookModel(
#         title=data.title, 
#         author=data.author,
#     )
#     session.add(new_book)
#     await session.commit()

# @app.get("/books")
# async def get_books():
#     query = select(BookModel)
#     await session.execute(query)
#     return result.scalars().all()

# from fastapi import FastAPI, HTTPException, Response
# from authx import AuthX, AuthXConfig
# from pydantic import BaseModel

# app = FastAPI()
# config = AuthXConfig()
# config.JWT_SECRET_KEY = "SECRET_KEY"
# config.JWT_ACCESS_COOKIE_NAME = "my_access_token"
# config.JWT_TOKEN_LOCATION = ["cookies"]

# security = AuthX(config=config)

# class UserLoginSchema(BaseModel):
#     username: str
#     password: str

# @app.post("/login") 
# def login(credentials: UserLoginSchema, response: Response):
#     if credentials.username == "test" and credentials.password == "test":
#         token = security.create_access_token(uid="24314")
#         response.set_cookie(config.JWT_ACCESS_COOKIE_NAME, token)
#         return{"Access_Token": token}
#     raise HTTPException(status_code=401, detail="Incorrect usename or password")

# @app.post("/protected", dependencies=[Depends(security.access_token_required)])
# def protected():
    # return{"data": "TOP SECRET"}

# import time
# import asyncio

# from fastapi import FastAPI, BackgroundTasks

# app = FastAPI()

# def sync_task():
#     time.sleep(3)
#     print("email синхронно")

# async def async_task():
#     await time.sleep(3)
#     print("Сторонний API")

# @app.post("/")
# async def some_route(bgt: BackgroundTasks):
#     # asyncio.create_task(async_task())
#     bgt.add_task(sync_task)
#     return{"ok": True}

# from fastapi import FastAPI, File, UploadFile
# from fastapi.responses import StreamingResponse, FileResponse

# app = FastAPI()

# @app.post("/files")
# async def upload_file(uploaded_file: UploadFile):
#     file = upload_file.file
#     filename = uploaded_file.filename
#     with open(filename, 'wb') as f:
#         f.write(file.read())

# @app.post("/multiple_files")
# async def upload_file(uploaded_file: UploadFile):
#     file = upload_file.file
#     filename = uploaded_file.filename
#     with open(f"1_{filename}", 'wb') as f:
#         f.write(file.read())

# @app.get("/files/{filename}")
# async def get_file(filename: str):
#     return FileResponse(filename)

# def iterfile(filename: str):
#     with open(filename, "r") as f:
#         while chunk := file.read(1024 * 1024):
#             yield chunk

# @app.get("/files/streaming/{filename}")
# async def get_streaming_file(filename: str):
#    return StreamingResponse(iterfile(filename), media_type="video/mp4")

# from fastapi import FastAPI

# app = FastAPI()

# @app.post("/")

from fastapi import FastAPI
import uvicorn

app = FastAPI()


@app.get("/users", tags=["Пользователи"], summary="Получение юзера")
async def get_users():
    return [{"id": 1, "name": "Artem"}]


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0")


