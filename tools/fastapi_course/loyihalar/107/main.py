from contextlib import asynccontextmanager
from datetime import datetime, timedelta, timezone
from typing import Annotated

import jwt
from fastapi import Depends, FastAPI, HTTPException, Query, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from pwdlib import PasswordHash
from pydantic import BaseModel, Field, SecretStr, StringConstraints, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict
from sqlalchemy import event
from sqlalchemy.exc import IntegrityError
from sqlmodel import Field as Ustun
from sqlmodel import Session, SQLModel, create_engine, select


# ---------- SOZLAMALAR ----------
class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    secret_key: SecretStr = Field(min_length=32)
    token_daqiqa: int = 30
    database_url: str = "sqlite:///blog.db"


settings = Settings()
ALGORITHM = "HS256"
password_hash = PasswordHash.recommended()
DUMMY_HASH = password_hash.hash("hech-kimning-paroli")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

engine = create_engine(settings.database_url)


def tashqi_kalitlarni_yoq(ulanish, _):
    ulanish.execute("PRAGMA foreign_keys = ON")


if engine.dialect.name == "sqlite":
    event.listen(engine, "connect", tashqi_kalitlarni_yoq)


# ---------- JADVALLAR ----------
class User(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    username: str = Ustun(unique=True, index=True)
    hashed_password: str
    created_at: datetime


class Post(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    author_id: int = Ustun(foreign_key="user.id", index=True)
    title: str
    body: str
    published: bool = False
    created_at: datetime
    updated_at: datetime | None = None


class Comment(SQLModel, table=True):
    id: int | None = Ustun(default=None, primary_key=True)
    post_id: int = Ustun(foreign_key="post.id", index=True, ondelete="CASCADE")
    author_id: int = Ustun(foreign_key="user.id")
    text: str
    created_at: datetime


# ---------- SO'ROV VA JAVOB MODELLARI ----------
Username = Annotated[str, StringConstraints(min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_]+$", to_lower=True)]
Sarlavha = Annotated[str, Field(min_length=1, max_length=150)]
Matn = Annotated[str, Field(min_length=1, max_length=50_000)]


class UserCreate(BaseModel):
    username: Username
    password: str = Field(min_length=8, max_length=100)


class UserPublic(BaseModel):
    id: int
    username: str


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class PostCreate(BaseModel):
    title: Sarlavha
    body: Matn
    published: bool = False


class PostUpdate(BaseModel):
    title: Sarlavha | None = None
    body: Matn | None = None
    published: bool | None = None

    @field_validator("*", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


class PostPublic(PostCreate):
    id: int
    author_id: int
    created_at: datetime
    updated_at: datetime | None


class CommentCreate(BaseModel):
    text: str = Field(min_length=1, max_length=1000)


# ---------- BAZA ----------
def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title="Blog API", version="3.0.0", lifespan=lifespan)


def now() -> datetime:
    return datetime.now(timezone.utc)


def saqla(session: Session, obj):
    session.add(obj)
    session.commit()
    session.refresh(obj)
    return obj


# ---------- AUTENTIFIKATSIYA ----------
def xato_401(detail: str) -> HTTPException:
    return HTTPException(status_code=401, detail=detail, headers={"WWW-Authenticate": "Bearer"})


def create_access_token(user_id: int) -> str:
    payload = {"sub": str(user_id), "exp": now() + timedelta(minutes=settings.token_daqiqa)}
    return jwt.encode(payload, settings.secret_key.get_secret_value(), algorithm=ALGORITHM)


def get_current_user(token: Annotated[str, Depends(oauth2_scheme)], session: SessionDep) -> User:
    try:
        payload = jwt.decode(
            token,
            settings.secret_key.get_secret_value(),
            algorithms=[ALGORITHM],
            options={"require": ["sub", "exp"]},
        )
        user = session.get(User, int(payload["sub"]))
    except (jwt.InvalidTokenError, ValueError):
        user = None
    if user is None:
        raise xato_401("Token yaroqsiz yoki muddati o'tgan")
    return user


CurrentUser = Annotated[User, Depends(get_current_user)]


@app.post("/auth/register", response_model=UserPublic, status_code=status.HTTP_201_CREATED)
def register(data: UserCreate, session: SessionDep):
    user = User(username=data.username, hashed_password=password_hash.hash(data.password), created_at=now())
    try:
        return saqla(session, user)
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Bu foydalanuvchi nomi band")


@app.post("/auth/login")
def login(form: Annotated[OAuth2PasswordRequestForm, Depends()], session: SessionDep) -> Token:
    user = session.exec(select(User).where(User.username == form.username.lower())).first()
    ok = password_hash.verify(form.password, user.hashed_password if user else DUMMY_HASH)
    if user is None or not ok:
        raise xato_401("Login yoki parol noto'g'ri")
    return Token(access_token=create_access_token(user.id))


@app.get("/users/me", response_model=UserPublic)
def read_me(user: CurrentUser):
    return user


# ---------- POSTLAR ----------
def post_topilmadi() -> HTTPException:
    return HTTPException(status_code=404, detail="Post topilmadi")


def get_published(post_id: int, session: SessionDep) -> Post:
    post = session.get(Post, post_id)
    if post is None or not post.published:
        raise post_topilmadi()
    return post


def get_own(post_id: int, user: CurrentUser, session: SessionDep) -> Post:
    post = session.get(Post, post_id)
    if post is None or (post.author_id != user.id and not post.published):
        raise post_topilmadi()
    if post.author_id != user.id:
        raise HTTPException(status_code=403, detail="Bu post sizniki emas")
    return post


PublishedPost = Annotated[Post, Depends(get_published)]
OwnPost = Annotated[Post, Depends(get_own)]


@app.post("/posts", response_model=PostPublic, status_code=status.HTTP_201_CREATED)
def create_post(data: PostCreate, user: CurrentUser, session: SessionDep):
    return saqla(session, Post(**data.model_dump(), author_id=user.id, created_at=now()))


@app.get("/posts", response_model=list[PostPublic])
def list_posts(
    session: SessionDep,
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    author_id: int | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
):
    stmt = select(Post).where(Post.published)
    if q:
        stmt = stmt.where(Post.title.icontains(q, autoescape=True))
    if author_id is not None:
        stmt = stmt.where(Post.author_id == author_id)
    return session.exec(stmt.order_by(Post.id.desc()).offset(skip).limit(limit)).all()


@app.get("/users/me/posts", response_model=list[PostPublic])
def my_posts(user: CurrentUser, session: SessionDep):
    return session.exec(select(Post).where(Post.author_id == user.id).order_by(Post.id.desc())).all()


@app.get("/posts/{post_id}", response_model=PostPublic)
def read_post(post: PublishedPost):
    return post


@app.patch("/posts/{post_id}", response_model=PostPublic)
def update_post(post: OwnPost, data: PostUpdate, session: SessionDep):
    post.sqlmodel_update(data.model_dump(exclude_unset=True) | {"updated_at": now()})
    return saqla(session, post)


@app.delete("/posts/{post_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(post: OwnPost, session: SessionDep):
    session.delete(post)
    session.commit()


# ---------- IZOHLAR ----------
@app.post("/posts/{post_id}/comments", response_model=Comment, status_code=status.HTTP_201_CREATED)
def add_comment(post: PublishedPost, data: CommentCreate, user: CurrentUser, session: SessionDep):
    return saqla(session, Comment(text=data.text, post_id=post.id, author_id=user.id, created_at=now()))


@app.get("/posts/{post_id}/comments", response_model=list[Comment])
def list_comments(post: PublishedPost, session: SessionDep):
    return session.exec(select(Comment).where(Comment.post_id == post.id).order_by(Comment.id)).all()
