from datetime import datetime

from pydantic import BaseModel
from pydantic import Field as PField
from sqlmodel import Field, SQLModel

EMAIL_PATTERN = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"


# ---------- Jadvallar ----------
class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True, index=True)
    email: str = Field(unique=True, index=True)
    hashed_password: str
    role: str = "student"  # student | admin
    is_active: bool = True
    created_at: datetime
    last_login_at: datetime | None = None


class RefreshToken(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    token_hash: str = Field(unique=True, index=True)
    expires_at: datetime
    revoked: bool = False


class PasswordResetToken(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    token_hash: str = Field(unique=True, index=True)
    expires_at: datetime
    used: bool = False


class LessonProgress(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    course: str = Field(index=True)
    lesson_id: str
    completed_at: datetime


class QuizAttempt(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    course: str
    topic_id: int
    lesson_id: str | None = None  # None = mavzu yakuniy testi
    score: int
    total: int
    created_at: datetime


class QuizAnswer(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    attempt_id: int = Field(foreign_key="quizattempt.id", index=True)
    user_id: int = Field(foreign_key="user.id", index=True)
    course: str = Field(index=True)
    topic_id: int
    question_key: str = Field(index=True)
    correct: bool
    created_at: datetime


# ---------- API sxemalari ----------
class RegisterIn(BaseModel):
    username: str = PField(min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_]+$")
    email: str = PField(max_length=120, pattern=EMAIL_PATTERN)
    password: str = PField(min_length=8, max_length=100)


class LoginIn(BaseModel):
    login: str = PField(min_length=3, max_length=120)  # username yoki email
    password: str = PField(min_length=1, max_length=100)


class RefreshIn(BaseModel):
    refresh_token: str


class ForgotIn(BaseModel):
    email: str = PField(max_length=120, pattern=EMAIL_PATTERN)


class ResetIn(BaseModel):
    token: str
    new_password: str = PField(min_length=8, max_length=100)


class UserPublic(BaseModel):
    id: int
    username: str
    email: str
    role: str


class AuthOut(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    user: UserPublic


class QuizSubmitIn(BaseModel):
    seed: str
    sig: str
    answers: list[int | None] = PField(max_length=50)


class ExerciseCheckIn(BaseModel):
    index: int = PField(ge=0, le=50)
    answer: str = PField(max_length=4000)  # SQL mashqlarida — butun so'rov


class CompleteIn(BaseModel):
    course: str
    lesson_id: str


class AdminUserUpdate(BaseModel):
    role: str | None = PField(default=None, pattern="^(student|admin)$")
    is_active: bool | None = None
