"""106-mavzu: 2-loyiha — Kutubxona API (SQLite, SQLModel).

STYLE = 2: qayta yozilgan. Eski yakuniy kodda topilgan va bu yerda tuzatilgan xatolar: `PATCH {"title": null}` -> 500; oxirgi nusxani
ikki kishi parallel olishi mumkin edi; tashqi kalitlar SQLite'da tekshirilmasdi; qidiruvda % belgisi.
Yakuniy kod: loyihalar/106/ (pytest bilan tekshiriladi).
"""
from pathlib import Path

STYLE = 2

_D = Path(__file__).resolve().parent / "loyihalar" / "106"
_MAIN = (_D / "main.py").read_text(encoding="utf8")
_TEST = (_D / "test_main.py").read_text(encoding="utf8")

TOPIC = {
    "id": 106,
    "group": "17-qism: Amaliy loyihalar",
    "title": "2-loyiha: Kutubxona API",
    "emoji": "📚",
    "description": "Uch jadvalli baza: muallif, kitob, qarz. Tashqi kalitlar, qidiruv tuzoqlari, atomik yangilash (oxirgi nusxani ikki kishi olmasin), N+1 so'rovlar va parallel testlar.",
}

LESSONS = [
    {
        "id": "106.1",
        "title": "Jadvallar va tashqi kalit",
        "body": [
            ("life", "Kutubxona daftarida uch ro'yxat bor: mualliflar, kitoblar va \"kim nimani oldi\". Kitob qatorida muallifning **raqami** yoziladi, ismi emas — ism bir joyda turadi, tuzatish ham bir joyda bo'ladi."),
            ("p", "1-loyihada ma'lumot xotirada edi va server o'chsa yo'qolardi. Endi SQLite bazasi (42-mavzu). Jadvallar va ularning bog'lanishi:"),
            ("table", [
                ["Jadval", "Asosiy ustunlar", "Bog'lanish"],
                ["`author`", "`name`, `born_year`", "—"],
                ["`book`", "`title`, `copies_total`, `copies_available`", "`author_id` → `author.id`"],
                ["`loan`", "`borrower`, `loaned_at`, `returned_at`", "`book_id` → `book.id`"],
            ]),
            ("p", "`author_id` — **tashqi kalit** (foreign key): \"bu raqamli muallif albatta bo'lishi kerak\". Lekin SQLite'da kutilmagan narsa bor — tekshiramiz:"),
            ("code", {
                "code": '''from sqlalchemy import event
from sqlalchemy.exc import IntegrityError
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Author(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    author_id: int = Field(foreign_key="author.id", index=True)


def tashqi_kalitlarni_yoq(ulanish, _):
    ulanish.execute("PRAGMA foreign_keys = ON")


for yoqilgan in [False, True]:
    engine = create_engine("sqlite://")
    if yoqilgan:
        event.listen(engine, "connect", tashqi_kalitlarni_yoq)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        s.add(Book(title="Egasiz kitob", author_id=999))
        try:
            s.commit()
            print("tekshiruv", yoqilgan, "-> saqlandi:", s.exec(select(Book.title, Book.author_id)).all())
        except IntegrityError as e:
            print("tekshiruv", yoqilgan, "->", e.orig)''',
                "out": '''tekshiruv False -> saqlandi: [('Egasiz kitob', 999)]
tekshiruv True -> FOREIGN KEY constraint failed''',
                "lines": [(14, "`foreign_key` — \"jadval.ustun\". `index=True` — muallif bo'yicha qidiruv tez bo'lsin."),
                          (18, "SQLite tashqi kalitlarni **standart holatda tekshirmaydi**. Har ulanishda yoqish kerak."),
                          (24, "Har yangi ulanish ochilganda funksiya chaqiriladi."),
                          (27, "999-muallif yo'q. O'chiq holatda baza buzuq ma'lumotni indamay qabul qildi!")],
            }),
            ("warn", "PostgreSQL va MySQL tashqi kalitni har doim tekshiradi. Shuning uchun SQLite'da o'tgan test serverda yiqilishi mumkin — yoki aksincha, SQLite'dagi ilovangizda \"egasiz\" qatorlar yig'ilib qoladi. Bu PRAGMA'ni **har** SQLite loyihasida yoqing."),
            ("h3", "Muallif o'chsa, kitobi-chi?"),
            ("code", {
                "code": '''from sqlalchemy import event
from sqlalchemy.exc import IntegrityError
from sqlmodel import Field, Session, SQLModel, create_engine, delete, func, select


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str


class Loan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id", ondelete="CASCADE")


class Review(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    book_id: int = Field(foreign_key="book.id")


engine = create_engine("sqlite://")
event.listen(engine, "connect", lambda u, _: u.execute("PRAGMA foreign_keys = ON"))
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    s.add_all([Book(id=1, title="A"), Book(id=2, title="B")])
    s.commit()
    s.add_all([Loan(book_id=1), Loan(book_id=1), Review(book_id=2)])
    s.commit()
    s.exec(delete(Book).where(Book.id == 1))
    s.commit()
    print("1-kitob o'chdi, qarz yozuvlari:", s.exec(select(func.count()).select_from(Loan)).one())
    try:
        s.exec(delete(Book).where(Book.id == 2))
    except IntegrityError as e:
        print("2-kitob:", e.orig)''',
                "out": '''1-kitob o'chdi, qarz yozuvlari: 0
2-kitob: FOREIGN KEY constraint failed''',
                "lines": [(13, "`CASCADE` — kitob o'chsa, qarz tarixi ham birga o'chadi."),
                          (18, "`ondelete` yo'q — baza o'chirishga **ruxsat bermaydi**, chunki sharh unga bog'langan. Ko'pincha shu xavfsizroq."),
                          (26, "Avval kitoblar saqlanadi: bog'langan qatorlar kitob borligini talab qiladi.")],
            }),
            ("summary", [
                "Tashqi kalit — bog'langan qator albatta borligini kafolatlaydi.",
                "SQLite'da uni `PRAGMA foreign_keys = ON` bilan har ulanishda yoqing.",
                "`ondelete=\"CASCADE\"` — birga o'chirish; standart — rad etish.",
                "Keyingi dars: CRUD va qidiruv.",
            ]),
        ],
        "exercises": [
            ("SQLite'da tashqi kalitni yoquvchi PRAGMA nomi?", ["foreign_keys", "PRAGMA foreign_keys = ON"]),
            ("Bog'langan qatorlarni birga o'chiruvchi `ondelete` qiymati?", ["CASCADE", "\"CASCADE\""]),
        ],
        "quiz": [
            ("SQLite tashqi kalitni standart holatda?", ["Tekshirmaydi", "Tekshiradi", "Xato beradi", "Bilmaydi"], "PRAGMA kerak."),
            ("Kitobda muallif ismi emas, raqami saqlanadi. Nega?", ["Ism bir joyda turadi", "Tezroq yoziladi", "SQLite talabi", "Maxfiylik"], "Takror yo'q."),
            ("`ondelete` ko'rsatilmasa, bog'langan kitobni o'chirish?", ["Baza rad etadi", "Birga o'chadi", "null bo'ladi", "Jim qoladi"], "Cheklov."),
            ("PRAGMA qachon bajariladi?", ["Har yangi ulanishda", "Bir marta, bazada saqlanadi", "Har so'rovda", "create_all da"], "Ulanish sozlamasi."),
            ("`index=True` nima beradi?", ["Qidiruvni tezlashtiradi", "Noyoblik", "Majburiylik", "Tartib"], "Indeks."),
        ],
    },
    {
        "id": "106.2",
        "title": "Kitoblar: yaratish, tahrir va qidiruv",
        "body": [
            ("p", "CRUD 42-mavzudagidek yoziladi. Bu darsda o'sha kodning **uch tuzog'iga** to'xtalamiz. Birinchisi — 1-loyihadagi tanish `null`. Baza bilan u boshqacha ko'rinadi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import field_validator
from sqlalchemy.pool import StaticPool
from sqlmodel import Field, Session, SQLModel, create_engine


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    year: int | None = None


class Sodda(SQLModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    year: int | None = Field(default=None, ge=0, le=2100)


class BookUpdate(Sodda):
    @field_validator("title", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    s.add(Book(title="Sarob", year=1943))
    s.commit()


def get_session():
    with Session(engine) as s:
        yield s


app = FastAPI()
SessionDep = Annotated[Session, Depends(get_session)]


def yangila(book_id: int, data: Sodda, s: Session) -> Book:
    book = s.get(Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Kitob topilmadi")
    book.sqlmodel_update(data.model_dump(exclude_unset=True))
    s.add(book)
    s.commit()
    s.refresh(book)
    return book


@app.patch("/sodda/{book_id}")
def sodda(book_id: int, data: Sodda, s: SessionDep) -> Book:
    return yangila(book_id, data, s)


@app.patch("/books/{book_id}")
def update_book(book_id: int, data: BookUpdate, s: SessionDep) -> Book:
    return yangila(book_id, data, s)


mijoz = TestClient(app, raise_server_exceptions=False)
for yol, tana in [("/sodda/1", {"title": None}), ("/books/1", {"title": None}), ("/books/1", {"year": None}), ("/books/1", {"year": 1944})]:
    r = mijoz.patch(yol, json=tana)
    print(yol, tana, "->", r.status_code, (r.json()["title"], r.json()["year"]) if r.status_code == 200 else "")''',
                "out": '''/sodda/1 {'title': None} -> 500 
/books/1 {'title': None} -> 422 
/books/1 {'year': None} -> 200 ('Sarob', None)
/books/1 {'year': 1944} -> 200 ('Sarob', 1944)''',
                "lines": [(21, "Validator faqat `title` uchun: `year` da `null` **ma'noli** — \"yili noma'lum\"."),
                          (50, "`sqlmodel_update` ham qiymatlarni tekshirmaydi. `title=None` bazagacha yetib boradi, u yerda NOT NULL cheklovi ishlaydi → 500."),
                          (68, "Xotirada bu jim buzilish edi, bazada esa — 500. Ikkalasi ham noto'g'ri: mijoz xatosi 422 bo'lishi kerak.")],
            }),
            ("h3", "Qidiruvdagi maxsus belgilar"),
            ("p", "SQL'ning `LIKE` buyrug'ida `%` — \"istalgan matn\", `_` — \"istalgan bitta belgi\". Foydalanuvchi ularni oddiy belgi deb yozsa, qidiruv noto'g'ri ishlaydi. Uchinchi tuzoq — kirill harflari:"),
            ("code", {
                "code": '''from sqlmodel import Field, Session, SQLModel, create_engine, select


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str


engine = create_engine("sqlite://")
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    s.add_all([Book(title=t) for t in ["100% matematika", "1000 va bir kecha", "a_b usuli", "Kimyo", "КИТОБ дунёси"]])
    s.commit()
    for q in ["0%", "a_", "KIM", "китоб"]:
        sodda = s.exec(select(Book.title).where(Book.title.ilike(f"%{q}%"))).all()
        togri = s.exec(select(Book.title).where(Book.title.icontains(q, autoescape=True))).all()
        print(f"{q!r}: ilike={sodda}  icontains={togri}")''',
                "out": ''''0%': ilike=['100% matematika', '1000 va bir kecha']  icontains=['100% matematika']
'a_': ilike=['100% matematika', '1000 va bir kecha', 'a_b usuli']  icontains=['a_b usuli']
'KIM': ilike=['Kimyo']  icontains=['Kimyo']
'китоб': ilike=[]  icontains=[]''',
                "lines": [(15, "`%0%%` — \"0 dan keyin istalgan narsa\": foiz belgisi yo'q kitob ham chiqdi."),
                          (16, "`autoescape=True` — foydalanuvchi matnidagi `%` va `_` oddiy belgiga aylantiriladi. SQL in'eksiyasidan esa ikkala usul ham himoyalangan: qiymat alohida yuboriladi."),
                          (17, "Oxirgi qator: SQLite'ning katta-kichik harf almashtirishi faqat lotin (ASCII) uchun — kirill harfida topmadi. PostgreSQL bunda ko'pincha to'g'ri ishlaydi.")],
            }),
            ("tip", "Katta bazada \"o'rtasidan\" qidirish (`%so'z%`) indeksdan foydalana olmaydi va sekinlashadi. Katta loyihada to'liq matnli qidiruv ishlatiladi (PostgreSQL full-text, Meilisearch, Elasticsearch)."),
            ("summary", [
                "`sqlmodel_update` tekshirmaydi: majburiy maydonda `null` ni modelda rad eting.",
                "`null` ma'noli maydon (`year`) ga validator kerak emas.",
                "Qidiruvda `icontains(q, autoescape=True)`.",
                "SQLite'da kirill harflari registri farqlanadi.",
                "Keyingi dars: qarzga olish — tranzaksiya va poyga.",
            ]),
        ],
        "exercises": [
            ("`icontains` da `%` va `_` ni oddiy belgiga aylantiruvchi parametr? (`...=True`)", ["autoescape", "autoescape=True"]),
            ("`LIKE` da istalgan bitta belgini bildiruvchi belgi?", ["_"]),
        ],
        "quiz": [
            ("NOT NULL ustunga `None` yozilsa?", ["IntegrityError → 500", "422", "404", "Bo'sh matn"], "Baza cheklovi."),
            ("`year: null` bu loyihada?", ["Ruxsat: yili noma'lum", "422", "500", "404"], "Ma'noli null."),
            ("`ilike(f\"%{q}%\")` da `q=\"%\"`?", ["Hammasini topadi", "Faqat % borini", "Xato", "Hech narsani"], "Maxsus belgi."),
            ("`ilike` ga foydalanuvchi matni — SQL in'eksiyami?", ["Yo'q, qiymat alohida yuboriladi", "Ha", "Faqat SQLite'da", "Faqat %da"], "Parametr."),
            ("SQLite'da `КИТОБ` va `китоб`?", ["Registr farqlanadi", "Bir xil", "Xato", "Ikkalasi topiladi"], "ASCII xolos."),
        ],
    },
    {
        "id": "106.3",
        "title": "Qarzga olish: oxirgi nusxani ikki kishi olmasin",
        "body": [
            ("life", "Do'konda oxirgi non. Ikki kishi bir vaqtda javonga qarab \"bor ekan\" deydi va ikkalasi ham pul to'laydi. Muammo qarash bilan olish **orasidagi** vaqtda."),
            ("p", "Qarz berish — ikki amal: `copies_available` ni kamaytirish va `loan` qatorini qo'shish. Ikkalasi bitta **tranzaksiya**da bo'lishi kerak: yo ikkalasi, yo hech biri. Lekin bu yetarli emas. Odatiy kodni ikki oqimda bir vaqtda ishga tushiramiz (to'siq ularni aynan xavfli joyda uchrashtiradi):"),
            ("code", {
                "code": '''import threading

from sqlmodel import Field, Session, SQLModel, create_engine, func, select, update


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    copies_available: int


class Loan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    borrower: str


engine = create_engine("sqlite:///kutubxona.db")
tosiq = threading.Barrier(2)


def sodda(kim: str) -> str:
    with Session(engine) as s:
        book = s.get(Book, 1)
        if book.copies_available < 1:
            return "409"
        tosiq.wait()
        book.copies_available -= 1
        s.add(Loan(borrower=kim))
        s.commit()
        return "201"


def atomik(kim: str) -> str:
    with Session(engine) as s:
        tosiq.wait()
        r = s.exec(update(Book).where(Book.id == 1, Book.copies_available > 0).values(copies_available=Book.copies_available - 1))
        if r.rowcount == 0:
            return "409"
        s.add(Loan(borrower=kim))
        s.commit()
        return "201"


for usul in [sodda, atomik]:
    SQLModel.metadata.drop_all(engine)
    SQLModel.metadata.create_all(engine)
    with Session(engine) as s:
        s.add(Book(id=1, copies_available=1))
        s.commit()
    natija = []
    oqimlar = [threading.Thread(target=lambda k=k: natija.append(usul(k))) for k in ["Ali", "Vali"]]
    [o.start() for o in oqimlar]
    [o.join() for o in oqimlar]
    with Session(engine) as s:
        print(f"{usul.__name__}: javoblar={sorted(natija)} qoldi={s.get(Book, 1).copies_available} qarzlar={s.exec(select(func.count()).select_from(Loan)).one()}")
engine.dispose()''',
                "out": '''sodda: javoblar=['201', '201'] qoldi=0 qarzlar=2
atomik: javoblar=['201', '409'] qoldi=0 qarzlar=1''',
                "lines": [(23, "Tekshiruv: \"bormi?\" — ikkala oqim ham 1 ta nusxani ko'rdi."),
                          (25, "Xavfli oraliq. Haqiqiy hayotda uni tasodif yaratadi, biz esa to'siq bilan."),
                          (26, "Ikkalasi ham 1 − 1 = 0 deb yozdi. Bitta kitob **ikki kishiga** berildi, hisob esa joyida ko'rinadi!"),
                          (35, "Tekshiruv va kamaytirish **bitta buyruqda**. Baza qatorni qulflaydi: ikkinchisi yangi qiymatni (0) ko'radi."),
                          (36, "`rowcount` — nechta qator o'zgardi. 0 bo'lsa — nusxa qolmagan, 409.")],
            }),
            ("idea", "Qoida: **\"o'qi → tekshir → yoz\"** ko'rinsa, o'rtaga boshqa so'rov tushishi mumkin. Shartni `UPDATE ... WHERE` ichiga olib kiring. Pul, joy, chipta, ombor — hammasida shu."),
            ("p", "Qaytarishda ham xuddi shu: tugma ikki marta bosilsa, nusxalar soni ikki marta oshmasligi kerak. Shart — `returned_at IS NULL`. O'chirishda esa: \"hamma nusxa joyida\" bo'lsagina o'chirish. Yakuniy kodda (106.5) uchala joy ham shunday yozilgan:"),
            ("table", [
                ["Amal", "Shart `WHERE` ichida", "0 qator o'zgarsa"],
                ["Olish", "`copies_available > 0`", "409 barcha nusxalar band"],
                ["Qaytarish", "`returned_at IS NULL`", "409 allaqachon qaytarilgan"],
                ["O'chirish", "`copies_available = copies_total`", "409 kitob qarzda"],
            ]),
            ("h3", "Ikkinchi qator yozilmasa-chi?"),
            ("code", {
                "code": '''from sqlmodel import Field, Session, SQLModel, create_engine, select, update


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    copies_available: int


engine = create_engine("sqlite://")
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    s.add(Book(id=1, copies_available=5))
    s.commit()

try:
    with Session(engine) as s:
        s.exec(update(Book).values(copies_available=Book.copies_available - 1))
        print("tranzaksiya ichida:", s.exec(select(Book.copies_available)).one())
        raise RuntimeError("loan yozilayotganda server xatosi")
except RuntimeError as e:
    print("xato:", e)

with Session(engine) as s:
    print("bazada:", s.exec(select(Book.copies_available)).one())''',
                "out": '''tranzaksiya ichida: 4
xato: loan yozilayotganda server xatosi
bazada: 5''',
                "lines": [(17, "Kamaytirildi, lekin hali `commit` yo'q — faqat shu sessiya ko'radi."),
                          (20, "`with` blokidan xato bilan chiqilsa, sessiya yopiladi va saqlanmagan o'zgarishlar **qaytariladi**."),
                          (24, "Nusxa yo'qolmadi. Shuning uchun ikki amal o'rtasida `commit()` qilmang — oxirida bitta.")],
            }),
            ("summary", [
                "Bog'liq amallar — bitta tranzaksiya, oxirida bitta `commit`.",
                "\"O'qi → tekshir → yoz\" xavfli; shartni `UPDATE ... WHERE` ga kiriting.",
                "`rowcount == 0` — shart bajarilmadi → 409.",
                "Keyingi dars: ro'yxatlar, N+1 va vaqt.",
            ]),
        ],
        "exercises": [
            ("Nechta qator o'zgarganini aytuvchi natija atributi?", ["rowcount", "r.rowcount"]),
            ("Nusxa qolmaganda mos status kod?", ["409"]),
        ],
        "quiz": [
            ("Poyga (race) qayerda paydo bo'ladi?", ["Tekshirish va yozish orasida", "Faqat SQLite'da", "Faqat GET'da", "commit'dan keyin"], "Oraliq."),
            ("Tranzaksiyaning o'zi poygani to'xtatadimi (bu misolda)?", ["Yo'q", "Ha", "Faqat commit bilan", "Faqat rollback bilan"], "Shart kerak."),
            ("Atomik yechim?", ["UPDATE ... WHERE shart", "time.sleep", "Ikki marta o'qish", "try/except"], "Bitta buyruq."),
            ("Ikki amal orasida `commit` xavfi?", ["Birinchisi yozilib, ikkinchisi yo'qolishi", "Sekinlik", "Xavf yo'q", "Qulf"], "Yarimta holat."),
            ("Qaytarish tugmasi ikki marta bosildi. To'g'ri javob?", ["200, keyin 409", "200, 200", "500", "404, 404"], "returned_at IS NULL."),
        ],
    },
    {
        "id": "106.4",
        "title": "Ro'yxatlar: N+1 muammosi va vaqt mintaqasi",
        "body": [
            ("p", "Frontend qarzlar ro'yxatida kitob nomi va muallifini ham ko'rsatmoqchi. Eng oson yo'l — har qarz uchun kitobni, har kitob uchun muallifni so'rash. Nechta SQL so'rovi ketishini **sanaymiz**:"),
            ("code", {
                "code": '''from sqlalchemy import event
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Author(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str


class Book(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    title: str
    author_id: int = Field(foreign_key="author.id")


class Loan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    borrower: str
    book_id: int = Field(foreign_key="book.id")


engine = create_engine("sqlite://")
SQLModel.metadata.create_all(engine)
with Session(engine) as s:
    s.add_all([Author(id=i, name=f"Muallif {i}") for i in range(1, 51)])
    s.add_all([Book(id=i, title=f"Kitob {i}", author_id=i) for i in range(1, 51)])
    s.add_all([Loan(id=i, borrower=f"Oquvchi {i}", book_id=i) for i in range(1, 51)])
    s.commit()

soni = []
event.listen(engine, "before_cursor_execute", lambda *a: soni.append(a[2]))


def sodda(s: Session) -> list[tuple]:
    natija = []
    for loan in s.exec(select(Loan)):
        book = s.get(Book, loan.book_id)
        natija.append((loan.borrower, book.title, s.get(Author, book.author_id).name))
    return natija


def join(s: Session) -> list[tuple]:
    return [tuple(q) for q in s.exec(select(Loan.borrower, Book.title, Author.name).join(Book, Loan.book_id == Book.id).join(Author))]


for usul in [sodda, join]:
    soni.clear()
    with Session(engine) as s:
        natija = usul(s)
    print(f"{usul.__name__}: {len(natija)} qator, {len(soni)} ta SQL so'rovi, birinchisi: {natija[0]}")''',
                "out": '''sodda: 50 qator, 101 ta SQL so'rovi, birinchisi: ('Oquvchi 1', 'Kitob 1', 'Muallif 1')
join: 50 qator, 1 ta SQL so'rovi, birinchisi: ('Oquvchi 1', 'Kitob 1', 'Muallif 1')''',
                "lines": [(31, "Har SQL buyrug'i oldidan chaqiriladi — sanoqchi."),
                          (37, "1 ta so'rov ro'yxat uchun, keyin **har qator uchun yana 2 ta**. Bu \"N+1 muammosi\" deyiladi."),
                          (43, "`join` — baza uch jadvalni o'zi birlashtiradi: bitta so'rov."),
                          (49, "SQLite'da farq sezilmaydi, lekin tarmoqdagi PostgreSQL'da har so'rov ~1 ms bo'lsa, 1000 qatorli ro'yxat ikki soniyaga cho'ziladi.")],
            }),
            ("h3", "Vaqt mintaqasi"),
            ("p", "Vaqtni UTC'da yozamiz (14.2). SQLite esa mintaqani **saqlamaydi**. Yangi SQLModel buni o'zi hal qiladi: `datetime` maydon mintaqasiz qiymatni rad etadi va o'qiganda UTC deb belgilaydi. Ustun turini qo'lda yozsangiz, bu himoya yo'qoladi:"),
            ("code", {
                "code": '''from datetime import datetime, timezone

from sqlalchemy import DateTime
from sqlalchemy.exc import StatementError
from sqlmodel import Field, Session, SQLModel, create_engine, select


class Loan(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    oddiy: datetime
    qolda: datetime = Field(sa_type=DateTime(timezone=True))


engine = create_engine("sqlite://")
SQLModel.metadata.create_all(engine)
utc = datetime(2026, 1, 5, 9, 0, tzinfo=timezone.utc)
mintaqasiz = datetime(2026, 1, 5, 9, 0)
with Session(engine) as s:
    s.add(Loan(oddiy=utc, qolda=utc))
    s.commit()
with Session(engine) as s:
    loan = s.exec(select(Loan)).one().model_dump(mode="json")
    print("oddiy:", loan["oddiy"], "| qolda:", loan["qolda"])
    s.add(Loan(oddiy=mintaqasiz, qolda=utc))
    try:
        s.commit()
    except StatementError as e:
        print(type(e.orig).__name__, str(e.orig)[:47])''',
                "out": '''oddiy: 2026-01-05T09:00:00Z | qolda: 2026-01-05T09:00:00
ValueError Datetime values must have timezone information.''',
                "lines": [(10, "Oddiy `datetime` — SQLModel ustunga o'zining UTC turini qo'yadi."),
                          (11, "SQLAlchemy turini qo'lda berdik: `timezone=True` SQLite'da ta'sir qilmaydi."),
                          (23, "`oddiy` oxirida `Z` bor (UTC), `qolda` da yo'q — frontend uni mahalliy vaqt deb o'ylaydi, Toshkentda 5 soat xato bo'ladi."),
                          (26, "Mintaqasiz vaqt jimgina yozilmaydi, xato beradi. `datetime.now()` emas, `datetime.now(timezone.utc)` yozing.")],
            }),
            ("tip", "Bu SQLModel 0.0.48 da tekshirilgan; eski versiyalarda `datetime` ham mintaqasiz qaytardi. O'z versiyangizda bir marta sinab ko'ring — yoki testga yozing (106.5 da bor)."),
            ("summary", [
                "Sikl ichida so'rov — N+1; yechim `join`.",
                "So'rovlarni sanab ko'ring: `before_cursor_execute`.",
                "`datetime` maydonga turni qo'lda bermang: SQLModel UTC'ni o'zi saqlaydi.",
                "Keyingi dars: testlar va to'liq kod.",
            ]),
        ],
        "exercises": [
            ("100 ta qator, har biriga 1 ta qo'shimcha so'rov. Jami nechta SQL?", ["101"]),
            ("Mintaqali hozirgi vaqt: `datetime.now(____)`?", ["timezone.utc", "UTC"]),
        ],
        "quiz": [
            ("N+1 muammosi?", ["Ro'yxat + har qatorga yana so'rov", "Ikki commit", "Ortiqcha ustun", "Indeks yo'qligi"], "Sikl ichida so'rov."),
            ("Yechim?", ["join", "sleep", "Ko'proq worker", "Kesh majburiy"], "Bitta so'rov."),
            ("SQLModel `datetime` maydoniga mintaqasiz vaqt yozilsa?", ["Xato beradi", "Jim saqlaydi", "UTC deb oladi", "Toshkent deb oladi"], "0.0.48 da."),
            ("JSON'da vaqt oxiridagi `Z`?", ["UTC", "Toshkent", "Xato", "Millisekund"], "Zulu."),
            ("N+1 qachon ko'proq seziladi?", ["Baza tarmoqda bo'lsa", "Kichik faylda", "Testda", "Hech qachon"], "Har so'rov — tarmoq vaqti."),
        ],
    },
    {
        "id": "106.5",
        "title": "Testlar va to'liq kod",
        "body": [
            ("p", "Quyida to'liq loyiha. Testlar ichida **parallel** testlar ham bor: 10 ta oqim 3 nusxali kitobni bir vaqtda olmoqchi bo'ladi. Keyin kodni ataylab buzib, testlar sezishini tekshiramiz:"),
            ("code", {
                "files": {"main.py": _MAIN, "test_main.py": _TEST},
                "code": '''import re
import subprocess
import sys
from pathlib import Path

ASL = Path("main.py").read_text(encoding="utf8")


def yiqilganlar() -> list[str]:
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-v", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")
    return [re.sub("test_", "", n) for n in re.findall(r"::(\\w+) FAILED", p.stdout)]


print("asl kod, yiqilganlar:", yiqilganlar())
buzishlar = {
    "null ruxsat": ("if v is None:", "if False:"),
    "autoescape yo'q": ("autoescape=True", "autoescape=False"),
    "olishda shart yo'q": (".where(Book.id == book_id, Book.copies_available > 0)", ".where(Book.id == book_id)"),
    "qaytarishda shart yo'q": (".where(Loan.id == loan_id, Loan.returned_at.is_(None))", ".where(Loan.id == loan_id)"),
    "muallif tekshiruvsiz": ("if session.get(Author, data.author_id) is None:", "if False:"),
    "tashqi kalit o'chiq": ("foreign_keys = ON", "foreign_keys = OFF"),
}
for nom, (eski, yangi) in buzishlar.items():
    assert eski in ASL
    Path("main.py").write_text(ASL.replace(eski, yangi), encoding="utf8")
    print(f"{nom}: {yiqilganlar()}")''',
                "out": '''asl kod, yiqilganlar: []
null ruxsat: ['patch_null']
autoescape yo'q: ['qidiruvda_foiz_oddiy_belgi']
olishda shart yo'q: ['olish_va_qaytarish', 'parallel_olishda_ortiqcha_berilmaydi']
qaytarishda shart yo'q: ['olish_va_qaytarish', 'parallel_qaytarish_bir_marta']
muallif tekshiruvsiz: ['yoq_muallifga_kitob_404']
tashqi kalit o'chiq: ['olish_va_qaytarish']''',
                "lines": [(10, "Har holatda alohida pytest jarayoni."),
                          (18, "Atomik shartni olib tashladik — parallel test ham, oddiy test ham sezishi kerak."),
                          (21, "Kitob o'chganda qarz tarixi qolib ketadi — olish/qaytarish testi sezadi."),
                          (26, "Har buzishda ro'yxat bo'sh emas — demak har xatoni qo'riqlaydigan test bor.")],
            }),
            ("p", "Testda nega `sqlite://` (xotira) emas, **fayl** (`tmp_path`)? Xotiradagi baza `StaticPool` bilan bitta ulanishni hamma oqimga beradi — parallel test haqiqiy sharoitni ko'rsatmaydi. Faylda har oqim o'z ulanishini oladi. `tmp_path` har testga yangi papka beradi."),
            ("warn", "SQLite bir vaqtda faqat **bitta** yozuvchiga ruxsat beradi, qolganlar navbat kutadi (standart 5 soniya, keyin `database is locked`). Kichik loyihaga yetadi; ko'p yozuvli ilovaga PostgreSQL kerak."),
            ("list", [
                "**Oson:** `genre` ustuni va `GET /books?genre=` filtri. (Eski `library.db` ni o'chiring — `create_all` mavjud jadvalga ustun qo'shmaydi.)",
                "**O'rta:** qarz muddati (`due_at`) va `GET /loans?overdue=true`.",
                "**Qiyin:** bir o'quvchi bir vaqtda 3 tadan ortiq kitob ololmasin — atomik qilib, parallel test bilan.",
            ]),
            ("summary", [
                "Parallel xatti-harakatni `ThreadPoolExecutor` bilan testlang.",
                "Parallel test uchun fayl-baza (`tmp_path`), xotira emas.",
                "Kodni buzing — test yiqilsin.",
                "Keyingi mavzu: 3-loyiha — blog, parol va JWT.",
            ]),
        ],
        "exercises": [
            ("Har testga yangi vaqtinchalik papka beruvchi pytest fixture'i?", ["tmp_path"]),
            ("SQLite bir vaqtda nechta yozuvchiga ruxsat beradi?", ["1", "bitta", "bir"]),
        ],
        "quiz": [
            ("Nega parallel testda fayl-baza?", ["Har oqim o'z ulanishini oladi", "Tezroq", "Majburiy", "Chiroyli"], "StaticPool bitta."),
            ("10 oqim, 3 nusxa. To'g'ri natija?", ["3 ta 201, 7 ta 409", "10 ta 201", "1 ta 201", "10 ta 409"], "Atomik."),
            ("`create_all` mavjud jadvalga yangi ustun?", ["Qo'shmaydi", "Qo'shadi", "Jadvalni o'chiradi", "Xato"], "Migratsiya kerak."),
            ("Buzilgan kodda testlar o'tsa?", ["Test yetishmaydi", "Kod yaxshi", "pytest xato", "Normal"], "Bo'shliq."),
            ("`database is locked`?", ["Boshqa yozuvchi qulflagan", "Parol xato", "Fayl yo'q", "Disk to'la"], "SQLite."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihani o'zingiz yozing va testlarni o'tkazing.",
    "2) `genre` ustuni, filtr va testni qo'shing. Eski bazani o'chirmasdan ustun qo'shish qanday bo'lishini o'ylab ko'ring (javob: migratsiya, 5-loyiha).",
    "3) `GET /loans` ga kitob nomini `join` bilan qo'shing va SQL sonini test bilan tekshiring.",
]

EXTRA = [
    ("SQLite tashqi kaliti?", ["PRAGMA bilan yoqiladi", "Har doim yoqiq", "Yo'q", "Sozlab bo'lmaydi"], "foreign_keys."),
    ("Oxirgi nusxa uchun poyga yechimi?", ["UPDATE ... WHERE + rowcount", "if + commit", "async def", "BackgroundTasks"], "Atomik."),
    ("N+1 yechimi?", ["join", "Ko'proq so'rov", "while", "limit"], "Bitta so'rov."),
    ("Qidiruvda % muammosi?", ["autoescape=True", "lower()", "strip()", "regex"], "icontains."),
    ("Parallel test vositasi?", ["ThreadPoolExecutor", "time.sleep", "for", "print"], "Oqimlar."),
]
