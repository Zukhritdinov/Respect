from contextlib import asynccontextmanager
from datetime import datetime, timezone
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, status
from pydantic import field_validator
from sqlalchemy import event
from sqlmodel import Field, Session, SQLModel, create_engine, delete, select, update


# ---------- MODELLAR ----------
class AuthorBase(SQLModel):
    name: str = Field(min_length=2, max_length=100, index=True)
    born_year: int | None = Field(default=None, ge=1000, le=2100)


class Author(AuthorBase, table=True):
    id: int | None = Field(default=None, primary_key=True)


class AuthorPublic(AuthorBase):
    id: int


class BookBase(SQLModel):
    title: str = Field(min_length=1, max_length=200, index=True)
    year: int | None = Field(default=None, ge=0, le=2100)
    author_id: int = Field(foreign_key="author.id", index=True)


class Book(BookBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    copies_total: int = 1
    copies_available: int = 1


class BookCreate(BookBase):
    copies_total: int = Field(default=1, ge=1, le=100)


class BookUpdate(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    year: int | None = Field(default=None, ge=0, le=2100)

    @field_validator("title", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


class BookPublic(BookBase):
    id: int
    copies_total: int
    copies_available: int


class LoanCreate(SQLModel):
    borrower: str = Field(min_length=2, max_length=100)


class Loan(LoanCreate, table=True):
    id: int | None = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id", index=True, ondelete="CASCADE")
    loaned_at: datetime
    returned_at: datetime | None = None


# ---------- BAZA ----------
engine = create_engine("sqlite:///library.db")


def tashqi_kalitlarni_yoq(ulanish, _):
    ulanish.execute("PRAGMA foreign_keys = ON")


event.listen(engine, "connect", tashqi_kalitlarni_yoq)


def get_session():
    with Session(engine) as session:
        yield session


SessionDep = Annotated[Session, Depends(get_session)]


@asynccontextmanager
async def lifespan(app: FastAPI):
    SQLModel.metadata.create_all(engine)
    yield


app = FastAPI(title="Kutubxona API", version="2.0.0", lifespan=lifespan)


def yoq(nima: str) -> HTTPException:
    return HTTPException(status_code=404, detail=f"{nima} topilmadi")


# ---------- MUALLIFLAR ----------
@app.post("/authors", response_model=AuthorPublic, status_code=status.HTTP_201_CREATED)
def create_author(data: AuthorBase, session: SessionDep):
    author = Author.model_validate(data)
    session.add(author)
    session.commit()
    session.refresh(author)
    return author


@app.get("/authors", response_model=list[AuthorPublic])
def list_authors(session: SessionDep):
    return session.exec(select(Author).order_by(Author.name)).all()


@app.get("/authors/{author_id}/books", response_model=list[BookPublic])
def author_books(author_id: int, session: SessionDep):
    if session.get(Author, author_id) is None:
        raise yoq("Muallif")
    return session.exec(select(Book).where(Book.author_id == author_id)).all()


# ---------- KITOBLAR ----------
def get_book_or_404(session: Session, book_id: int) -> Book:
    book = session.get(Book, book_id)
    if book is None:
        raise yoq("Kitob")
    return book


@app.post("/books", response_model=BookPublic, status_code=status.HTTP_201_CREATED)
def create_book(data: BookCreate, session: SessionDep):
    if session.get(Author, data.author_id) is None:
        raise yoq("Muallif")
    book = Book.model_validate(data, update={"copies_available": data.copies_total})
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


@app.get("/books", response_model=list[BookPublic])
def list_books(
    session: SessionDep,
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    author_id: int | None = None,
    only_available: bool = False,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
):
    stmt = select(Book)
    if q:
        stmt = stmt.where(Book.title.icontains(q, autoescape=True))
    if author_id is not None:
        stmt = stmt.where(Book.author_id == author_id)
    if only_available:
        stmt = stmt.where(Book.copies_available > 0)
    return session.exec(stmt.order_by(Book.id).offset(skip).limit(limit)).all()


@app.get("/books/{book_id}", response_model=BookPublic)
def read_book(book_id: int, session: SessionDep):
    return get_book_or_404(session, book_id)


@app.patch("/books/{book_id}", response_model=BookPublic)
def update_book(book_id: int, data: BookUpdate, session: SessionDep):
    book = get_book_or_404(session, book_id)
    book.sqlmodel_update(data.model_dump(exclude_unset=True))
    session.add(book)
    session.commit()
    session.refresh(book)
    return book


@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, session: SessionDep):
    get_book_or_404(session, book_id)
    r = session.exec(delete(Book).where(Book.id == book_id, Book.copies_available == Book.copies_total))
    if r.rowcount == 0:
        raise HTTPException(status_code=409, detail="Kitob qarzda, o'chirib bo'lmaydi")
    session.commit()


# ---------- QARZGA OLISH ----------
@app.post("/books/{book_id}/borrow", response_model=Loan, status_code=status.HTTP_201_CREATED)
def borrow_book(book_id: int, data: LoanCreate, session: SessionDep):
    get_book_or_404(session, book_id)
    r = session.exec(
        update(Book)
        .where(Book.id == book_id, Book.copies_available > 0)
        .values(copies_available=Book.copies_available - 1)
    )
    if r.rowcount == 0:
        raise HTTPException(status_code=409, detail="Barcha nusxalar band")
    loan = Loan(book_id=book_id, borrower=data.borrower, loaned_at=datetime.now(timezone.utc))
    session.add(loan)
    session.commit()
    session.refresh(loan)
    return loan


@app.post("/loans/{loan_id}/return", response_model=Loan)
def return_book(loan_id: int, session: SessionDep):
    loan = session.get(Loan, loan_id)
    if loan is None:
        raise yoq("Qarz yozuvi")
    r = session.exec(
        update(Loan)
        .where(Loan.id == loan_id, Loan.returned_at.is_(None))
        .values(returned_at=datetime.now(timezone.utc))
    )
    if r.rowcount == 0:
        raise HTTPException(status_code=409, detail="Allaqachon qaytarilgan")
    session.exec(update(Book).where(Book.id == loan.book_id).values(copies_available=Book.copies_available + 1))
    session.commit()
    session.refresh(loan)
    return loan


@app.get("/loans", response_model=list[Loan])
def list_loans(session: SessionDep, active: bool = False):
    stmt = select(Loan)
    if active:
        stmt = stmt.where(Loan.returned_at.is_(None))
    return session.exec(stmt.order_by(Loan.id)).all()
