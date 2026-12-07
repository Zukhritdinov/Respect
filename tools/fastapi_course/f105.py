"""105-mavzu: 1-loyiha — Eslatmalar API (xotirada).

STYLE = 2: qayta yozilgan. Eski darsdagi yakuniy kodda `PATCH {"title": null}` eslatma sarlavhasini null qilib qo'yardi — bu yerda
xato ko'rsatiladi, tuzatiladi va testga aylantiriladi. Yakuniy kod va pytest haqiqatan ishga tushiriladi.
Nomlar (title, text, tags, notes) saytdagi mini-konsol bilan bir xil.
"""

STYLE = 2

_MAIN = '''from datetime import datetime, timezone
from typing import Annotated

from fastapi import FastAPI, HTTPException, Query, status
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="Eslatmalar API", version="1.0.0")

Title = Annotated[str, Field(min_length=1, max_length=100)]
Text = Annotated[str, Field(max_length=10_000)]
Tags = Annotated[list[str], Field(max_length=20)]


class NoteCreate(BaseModel):
    title: Title
    text: Text = ""
    tags: Tags = []


class Note(NoteCreate):
    id: int
    created_at: datetime


class NoteUpdate(BaseModel):
    title: Title | None = None
    text: Text | None = None
    tags: Tags | None = None

    @field_validator("*", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


notes: dict[int, Note] = {}
next_id = 1


def get_or_404(note_id: int) -> Note:
    note = notes.get(note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Eslatma topilmadi")
    return note


@app.get("/")
async def root():
    return {"message": "Eslatmalar API ishlayapti", "docs": "/docs"}


@app.post("/notes", status_code=status.HTTP_201_CREATED)
async def create_note(data: NoteCreate) -> Note:
    global next_id
    note = Note(id=next_id, created_at=datetime.now(timezone.utc), **data.model_dump())
    notes[next_id] = note
    next_id += 1
    return note


@app.get("/notes")
async def list_notes(
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    tag: str | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
) -> list[Note]:
    result = list(notes.values())
    if q:
        result = [n for n in result if q.lower() in f"{n.title} {n.text}".lower()]
    if tag:
        result = [n for n in result if tag in n.tags]
    return result[skip : skip + limit]


@app.get("/notes/{note_id}")
async def read_note(note_id: int) -> Note:
    return get_or_404(note_id)


@app.patch("/notes/{note_id}")
async def update_note(note_id: int, data: NoteUpdate) -> Note:
    note = get_or_404(note_id)
    notes[note_id] = note.model_copy(update=data.model_dump(exclude_unset=True))
    return notes[note_id]


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(note_id: int) -> None:
    get_or_404(note_id)
    del notes[note_id]
'''

_TEST = '''import main
import pytest
from fastapi.testclient import TestClient

client = TestClient(main.app)


@pytest.fixture(autouse=True)
def toza_xotira():
    main.notes.clear()
    main.next_id = 1


def yarat(**maydonlar):
    return client.post("/notes", json={"title": "Non olish", **maydonlar}).json()


def test_yaratish_va_oqish():
    r = client.post("/notes", json={"title": "Non olish", "tags": ["uy"]})
    assert r.status_code == 201
    assert r.json()["id"] == 1
    assert client.get("/notes/1").json() == r.json()


def test_yoq_eslatma_404():
    assert client.get("/notes/99").status_code == 404
    assert client.patch("/notes/99", json={"text": "a"}).status_code == 404
    assert client.delete("/notes/99").status_code == 404


@pytest.mark.parametrize("tana", [{}, {"title": ""}, {"title": "a" * 101}, {"title": "a", "tags": "uy"}])
def test_notogri_tana_422(tana):
    assert client.post("/notes", json=tana).status_code == 422


def test_patch_faqat_yuborilganni_ozgartiradi():
    yarat(text="eski", tags=["uy"])
    r = client.patch("/notes/1", json={"text": "yangi"}).json()
    assert (r["title"], r["text"], r["tags"]) == ("Non olish", "yangi", ["uy"])


def test_patch_null_422_va_malumot_buzilmaydi():
    yarat()
    assert client.patch("/notes/1", json={"title": None}).status_code == 422
    assert client.get("/notes/1").json()["title"] == "Non olish"


def test_ochirish():
    yarat()
    assert client.delete("/notes/1").status_code == 204
    assert client.get("/notes/1").status_code == 404


def test_qidiruv_va_sahifalash():
    for i in range(5):
        yarat(title=f"Eslatma {i}", tags=["a"] if i % 2 == 0 else [])
    assert len(client.get("/notes", params={"tag": "a"}).json()) == 3
    assert [n["title"] for n in client.get("/notes", params={"q": "ESLATMA 3"}).json()] == ["Eslatma 3"]
    assert len(client.get("/notes", params={"skip": 3}).json()) == 2
    assert client.get("/notes", params={"limit": 51}).status_code == 422
'''

TOPIC = {
    "id": 105,
    "group": "17-qism: Amaliy loyihalar",
    "title": "1-loyiha: Eslatmalar API",
    "emoji": "📒",
    "description": "Birinchi to'liq loyiha: rejadan testgacha. Modellar, CRUD, qidiruv va sahifalash, PATCH'dagi yashirin xato, pytest va kodni qasddan buzib testlarni sinash.",
}

LESSONS = [
    {
        "id": "105.1",
        "title": "Reja, muhit va modellar",
        "body": [
            ("life", "Daftar tutganmisiz? Yangi sahifa yozasiz, varaqlab topasiz, xatoni tuzatasiz, keraksizini yirtasiz. Dasturlashda bu to'rt harakat **CRUD** deyiladi: create, read, update, delete. Birinchi loyiha — raqamli daftarning orqa qismi (backend)."),
            ("p", "Kod yozishdan oldin **xarita** chizamiz: foydalanuvchi nima qiladi, qanday so'rov ketadi, qanday javob keladi:"),
            ("table", [
                ["Harakat", "So'rov", "Javob"],
                ["Yangi eslatma", "`POST /notes`", "201 va eslatma, xato tana — 422"],
                ["Hammasini ko'rish, qidirish", "`GET /notes?q=...&tag=...`", "200 va ro'yxat"],
                ["Bittasini ochish", "`GET /notes/{id}`", "200 yoki 404"],
                ["Tahrirlash", "`PATCH /notes/{id}`", "200, 404 yoki 422"],
                ["O'chirish", "`DELETE /notes/{id}`", "204 yoki 404"],
            ]),
            ("p", "Muhitni tayyorlaymiz (3.1). Har loyihaga alohida `.venv` — paketlar aralashmaydi:"),
            ("shell", "mkdir eslatmalar\ncd eslatmalar\npython -m venv .venv\n.venv\\Scripts\\activate\npip install \"fastapi[standard]\" pytest"),
            ("tip", "Linux va macOS'da muhit `source .venv/bin/activate` bilan yoqiladi. Keyingi darslarda butun ilova bitta `main.py` da bo'ladi; qismlarga bo'lishni 4-loyihada qilamiz."),
            ("h3", "Uch model — uch vazifa"),
            ("p", "Mijoz `id` va yaratilgan vaqtni **o'zi belgilamasligi** kerak, tahrirda esa hamma maydon ixtiyoriy. Shuning uchun bitta emas, uchta model yozamiz (20-mavzu):"),
            ("code", {
                "code": '''from datetime import datetime, timezone
from typing import Annotated

from pydantic import BaseModel, Field, ValidationError

Title = Annotated[str, Field(min_length=1, max_length=100)]
Text = Annotated[str, Field(max_length=10_000)]
Tags = Annotated[list[str], Field(max_length=20)]


class NoteCreate(BaseModel):
    title: Title
    text: Text = ""
    tags: Tags = []


class Note(NoteCreate):
    id: int
    created_at: datetime


class NoteUpdate(BaseModel):
    title: Title | None = None
    text: Text | None = None
    tags: Tags | None = None


keldi = NoteCreate.model_validate({"title": "Non olish", "id": 777})
print(keldi)
eslatma = Note(id=1, created_at=datetime(2026, 1, 5, tzinfo=timezone.utc), **keldi.model_dump())
print(eslatma.id, eslatma.title, eslatma.tags)
print("tahrir:", NoteUpdate(text="2 ta").model_dump(exclude_unset=True))
for tana in [{}, {"title": ""}, {"title": "x" * 101}]:
    try:
        NoteCreate.model_validate(tana)
    except ValidationError as e:
        print(e.errors()[0]["type"])''',
                "out": '''title='Non olish' text='' tags=[]
1 Non olish []
tahrir: {'text': '2 ta'}
missing
string_too_short
string_too_long''',
                "lines": [(6, "Qoidani bir marta yozib, ikki modelda ishlatamiz. Chegara — himoya ham: kimdir 1 GB sarlavha yubora olmaydi."),
                          (14, "Pydantic har obyektga yangi ro'yxat beradi. Oddiy funksiyada `def f(x=[])` esa xavfli — hamma chaqiruv bitta ro'yxatni bo'lishadi."),
                          (17, "Meros: `NoteCreate` maydonlari + server to'ldiradigan ikkitasi."),
                          (28, "Mijoz `id: 777` yubordi — modelda yo'q, e'tiborsiz qoldi. Id'ni server beradi."),
                          (32, "`exclude_unset` — faqat **yuborilgan** maydonlar (29-mavzu).")],
            }),
            ("summary", [
                "Avval xarita (so'rov → javob), keyin kod.",
                "Yaratish, javob va tahrir uchun alohida modellar.",
                "Matn va ro'yxatlarga yuqori chegara qo'ying.",
                "Keyingi dars: yaratish, ro'yxat va 404.",
            ]),
        ],
        "exercises": [
            ("Yaratilganda qaytadigan status kod?", ["201"]),
            ("Faqat yuborilgan maydonlarni oladigan `model_dump` parametri? (`...=True`)", ["exclude_unset", "exclude_unset=True"]),
        ],
        "quiz": [
            ("Eslatma `id` sini kim belgilaydi?", ["Server", "Mijoz", "Brauzer", "Swagger"], "Mijozga ishonmaymiz."),
            ("`Note(NoteCreate)` bu?", ["Meros", "Nusxa", "Funksiya", "Import"], "Maydonlar o'tadi."),
            ("Nega `max_length` kerak?", ["Haddan katta ma'lumotdan himoya", "Chiroyli ko'rinish", "Tezroq yozish", "Majburiy sintaksis"], "Himoya."),
            ("Tahrir modelida maydonlar?", ["Ixtiyoriy", "Hammasi majburiy", "Faqat id", "Yo'q"], "PATCH."),
            ("Modelda yo'q maydon yuborilsa (standart holat)?", ["E'tiborsiz qoladi", "Saqlanadi", "500", "Server to'xtaydi"], "ignore."),
        ],
    },
    {
        "id": "105.2",
        "title": "Yaratish, ro'yxat va 404",
        "body": [
            ("p", "Hozircha \"javon\" — oddiy Python lug'ati: kalit — raqam, qiymat — eslatma. Eng sodda variantdan boshlaymiz va uning kamchiligini ko'ramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

app = FastAPI()
notes = {1: {"id": 1, "title": "Non olish"}}


@app.get("/sodda/{note_id}")
async def sodda(note_id: int):
    return notes[note_id]


def get_or_404(note_id: int) -> dict:
    note = notes.get(note_id)
    if note is None:
        raise HTTPException(status_code=404, detail="Eslatma topilmadi")
    return note


@app.get("/notes/{note_id}")
async def read_note(note_id: int):
    return get_or_404(note_id)


mijoz = TestClient(app, raise_server_exceptions=False)
for yol in ["/sodda/1", "/sodda/99", "/notes/1", "/notes/99", "/notes/abc"]:
    print(yol, "->", mijoz.get(yol).status_code)''',
                "out": '''/sodda/1 -> 200
/sodda/99 -> 500
/notes/1 -> 200
/notes/99 -> 404
/notes/abc -> 422''',
                "lines": [(10, "Yo'q raqam so'ralsa `KeyError` → **500**: \"server buzildi\". Aslida xato mijozda."),
                          (13, "Yordamchi: topadi yoki 404 beradi. Uni GET, PATCH va DELETE birga ishlatadi — kod takrorlanmaydi."),
                          (27, "`abc` — 404 emas, **422**: yo'l parametri son bo'lishi kerak.")],
            }),
            ("h3", "Yaratish va ro'yxat"),
            ("code", {
                "code": '''from datetime import datetime, timezone

from fastapi import FastAPI, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    title: str = Field(min_length=1, max_length=100)
    tags: list[str] = []


class Note(NoteCreate):
    id: int
    created_at: datetime


app = FastAPI()
notes: dict[int, Note] = {}
next_id = 1


@app.post("/notes", status_code=status.HTTP_201_CREATED)
async def create_note(data: NoteCreate) -> Note:
    global next_id
    note = Note(id=next_id, created_at=datetime.now(timezone.utc), **data.model_dump())
    notes[next_id] = note
    next_id += 1
    return note


@app.get("/notes")
async def list_notes() -> list[Note]:
    return list(notes.values())


mijoz = TestClient(app)
for tana in [{"title": "Non olish", "tags": ["uy"]}, {"title": "Dars"}, {"title": ""}]:
    r = mijoz.post("/notes", json=tana)
    print(r.status_code, r.json().get("id"))
print([(n["id"], n["title"], n["tags"]) for n in mijoz.get("/notes").json()])
print("xotirada:", list(notes), "| keyingi raqam:", next_id)''',
                "out": '''201 1
201 2
422 None
[(1, 'Non olish', ['uy']), (2, 'Dars', [])]
xotirada: [1, 2] | keyingi raqam: 3''',
                "lines": [(24, "Qaytish turi `Note` — javob shu modelga moslab beriladi va hujjatda ko'rinadi."),
                          (25, "`global` — funksiya tashqi o'zgaruvchini o'zgartirmoqchi."),
                          (26, "Vaqt doim UTC'da (14.2): har xil mintaqadagi foydalanuvchilar chalkashmaydi."),
                          (28, "Xato tana saqlanmadi, raqam ham sarflanmadi.")],
            }),
            ("idea", "Nega bu yerda `async def`? Ichida `await` yo'q, ya'ni `next_id` ni o'qish va oshirish orasida boshqa so'rov aralasha olmaydi. Oddiy `def` bo'lganda so'rovlar turli oqimlarda parallel ishlab, ikki eslatma **bir xil raqam** olishi mumkin edi (2.7). Bu hiyla faqat **bitta** server jarayonida ishlaydi; haqiqiy ilovada raqamni baza beradi."),
            ("warn", "Server qayta ishga tushsa, xotiradagi hamma eslatma yo'qoladi. Bir nechta worker (92) ishlatilsa, har birining lug'ati **alohida** bo'ladi. 2-loyihada bazaga o'tamiz."),
            ("summary", [
                "Yo'q raqam — `KeyError`/500 emas, 404.",
                "`get_or_404` — bitta joyda, hamma endpoint uchun.",
                "`POST` 201 va yaratilgan obyektni qaytaradi.",
                "Keyingi dars: tahrirlash va o'chirish.",
            ]),
        ],
        "exercises": [
            ("Lug'atdan xatosiz o'qish metodi (yo'q bo'lsa `None`)?", ["get", ".get", "get()"]),
            ("`/notes/abc` (yo'l parametri `int`) qaysi status beradi?", ["422"]),
        ],
        "quiz": [
            ("`notes[99]` (yo'q kalit) endpoint'da?", ["500", "404", "422", "200"], "KeyError."),
            ("`raise HTTPException(404)` nima qiladi?", ["Ijroni to'xtatib 404 qaytaradi", "Log yozadi", "Serverni to'xtatadi", "None qaytaradi"], "Istisno."),
            ("Xotiradagi lug'at serverni qayta yoqqanda?", ["Bo'shaydi", "Saqlanadi", "Bazaga o'tadi", "Faylga yoziladi"], "Vaqtinchalik."),
            ("Ikki worker'da `notes`?", ["Har birida alohida", "Umumiy", "Xato", "Sinxronlanadi"], "Alohida jarayon."),
            ("422 bo'lgan POST'dan keyin `next_id`?", ["O'zgarmaydi", "Oshadi", "0", "Kamayadi"], "Funksiya chaqirilmagan."),
        ],
    },
    {
        "id": "105.3",
        "title": "Tahrirlash (PATCH) va o'chirish",
        "body": [
            ("p", "Daftarda bitta so'zni tuzatish uchun sahifani qayta yozmaysiz. `PATCH` ham shunday: faqat yuborilgan maydon o'zgaradi. Ko'pchilik (avvalgi darsimiz ham) quyidagicha yozadi. Ishlaydi — lekin ichida **yashirin xato** bor:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class Note(BaseModel):
    id: int
    title: str = Field(min_length=1, max_length=100)
    text: str = ""


class NoteUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=100)
    text: str | None = None


app = FastAPI()
notes = {1: Note(id=1, title="Non olish")}


@app.patch("/notes/{note_id}")
async def update_note(note_id: int, data: NoteUpdate):
    changes = data.model_dump(exclude_unset=True)
    notes[note_id] = notes[note_id].model_copy(update=changes)
    return notes[note_id].model_dump(warnings=False)


mijoz = TestClient(app)
for tana in [{"text": "2 ta"}, {"title": ""}, {"title": None}]:
    r = mijoz.patch("/notes/1", json=tana)
    print(tana, "->", r.status_code, r.json() if r.status_code == 200 else "rad etildi")''',
                "out": '''{'text': '2 ta'} -> 200 {'id': 1, 'title': 'Non olish', 'text': '2 ta'}
{'title': ''} -> 422 rad etildi
{'title': None} -> 200 {'id': 1, 'title': None, 'text': '2 ta'}''',
                "lines": [(13, "`str | None` — \"matn yoki null\". Biz `None` ni \"yuborilmadi\" degan ma'noda yozdik, lekin mijoz `null` ni **ataylab ham** yubora oladi."),
                          (23, "`null` yuborilgan bo'lsa, u ham \"yuborilgan maydon\" hisoblanadi."),
                          (24, "`model_copy` qiymatlarni **tekshirmaydi** (29.3): `title=None` bo'lgan buzuq eslatma saqlandi!")],
            }),
            ("p", "Oxirgi qatorga qarang: majburiy sarlavha `None` bo'lib qoldi. Endi `note.title.lower()` kabi oddiy kod `AttributeError` beradi, hujjatdagi \"title — matn\" degan va'da esa yolg'on bo'ldi. Tuzatish — tahrir modelida `null` ni ochiq rad etish:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, HTTPException, status
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field, field_validator

Title = Annotated[str, Field(min_length=1, max_length=100)]


class Note(BaseModel):
    id: int
    title: Title
    text: str = ""


class NoteUpdate(BaseModel):
    title: Title | None = None
    text: str | None = None

    @field_validator("*", mode="before")
    @classmethod
    def null_mumkin_emas(cls, v):
        if v is None:
            raise ValueError("null yuborib bo'lmaydi")
        return v


app = FastAPI()
notes = {1: Note(id=1, title="Non olish")}


def get_or_404(note_id: int) -> Note:
    if note_id not in notes:
        raise HTTPException(status_code=404, detail="Eslatma topilmadi")
    return notes[note_id]


@app.patch("/notes/{note_id}")
async def update_note(note_id: int, data: NoteUpdate) -> Note:
    note = get_or_404(note_id)
    notes[note_id] = note.model_copy(update=data.model_dump(exclude_unset=True))
    return notes[note_id]


@app.delete("/notes/{note_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_note(note_id: int) -> None:
    get_or_404(note_id)
    del notes[note_id]


mijoz = TestClient(app)
for tana in [{"text": "2 ta"}, {"title": None}, {}]:
    r = mijoz.patch("/notes/1", json=tana)
    print(tana, "->", r.status_code, r.json() if r.status_code == 200 else r.json()["detail"][0]["msg"])
for _ in range(2):
    r = mijoz.delete("/notes/1")
    print("DELETE ->", r.status_code, r.content)''',
                "out": '{\'text\': \'2 ta\'} -> 200 {\'id\': 1, \'title\': \'Non olish\', \'text\': \'2 ta\'}\n{\'title\': None} -> 422 Value error, null yuborib bo\'lmaydi\n{} -> 200 {\'id\': 1, \'title\': \'Non olish\', \'text\': \'2 ta\'}\nDELETE -> 204 b\'\'\nDELETE -> 404 b\'{"detail":"Eslatma topilmadi"}\'',
                "lines": [(20, "`\"*\"` — hamma maydonga. Standart qiymat (`None`) validatordan **o'tmaydi**, faqat mijoz yuborgani tekshiriladi — shuning uchun maydonni tushirib qoldirsa bo'ladi."),
                          (41, "Endi `exclude_unset` natijasida `None` bo'lishi mumkin emas."),
                          (45, "204 — \"bajarildi, aytadigan gap yo'q\": javob tanasi bo'sh."),
                          (57, "Ikkinchi o'chirish — 404: eslatma endi yo'q.")],
            }),
            ("tip", "`null` ma'noli bo'lgan maydon ham bo'ladi: masalan, `deadline: date | None` — \"muddat olib tashlandi\". Unday maydonni validatorga qo'shmang. Har maydon uchun o'zingizdan so'rang: \"`null` bu yerda nimani bildiradi?\""),
            ("table", [
                ["So'rov", "Ma'nosi"],
                ["`PATCH {\"text\": \"a\"}`", "Faqat matn o'zgaradi"],
                ["`PATCH {}`", "Hech narsa o'zgarmaydi — xato emas"],
                ["`PATCH {\"title\": null}`", "Majburiy maydonni bo'shatish urinishi — 422"],
                ["`PUT {...}`", "Butun eslatmani almashtirish (29-mavzu)"],
            ]),
            ("summary", [
                "`PATCH`: `exclude_unset` + `model_copy` — faqat yuborilgan maydonlar.",
                "`model_copy` tekshirmaydi: `null` ni modelda rad eting.",
                "`DELETE` — 204, tanasiz; yo'q bo'lsa 404.",
                "Keyingi dars: qidiruv va sahifalash.",
            ]),
        ],
        "exercises": [
            ("Tanasiz muvaffaqiyat status kodi?", ["204"]),
            ("`field_validator` da hamma maydonni bildiruvchi belgi?", ["*", "\"*\""]),
        ],
        "quiz": [
            ("`model_copy(update=...)` qiymatlarni tekshiradimi?", ["Yo'q", "Ha", "Faqat sonlarni", "Faqat matnni"], "29.3."),
            ("`PATCH {\"title\": null}` da `exclude_unset`?", ["title ni o'tkazadi", "title ni tashlaydi", "Xato beradi", "Bo'sh matn qiladi"], "Yuborilgan."),
            ("Standart qiymat validatordan o'tadimi (standart holat)?", ["Yo'q", "Ha", "Faqat before", "Xato"], "validate_default=False."),
            ("`PATCH {}`?", ["O'zgarishsiz 200", "422", "404", "500"], "Hech narsa yuborilmagan."),
            ("`null` qachon ruxsat etiladi?", ["Maydonda ma'nosi bo'lsa", "Har doim", "Hech qachon", "Faqat GET'da"], "Masalan muddat."),
        ],
    },
    {
        "id": "105.4",
        "title": "Qidiruv, filtr va sahifalash",
        "body": [
            ("p", "Eslatmalar ko'paygach, hammasini bir martada qaytarish — sekin va keraksiz. So'z bo'yicha qidiruv, teg bo'yicha filtr va **sahifalash** qo'shamiz. Parametrlarning chegaralari FastAPI tomonidan tekshiriladi (5, 7-mavzular):"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel


class Note(BaseModel):
    id: int
    title: str
    text: str = ""
    tags: list[str] = []


app = FastAPI()
notes = {i: Note(id=i, title=f"Eslatma {i}", tags=["uy"] if i % 5 == 0 else []) for i in range(1, 26)}
notes[26] = Note(id=26, title="Bozor", text="NON va sut", tags=["uy"])


@app.get("/notes")
async def list_notes(
    q: Annotated[str | None, Query(min_length=2, max_length=50)] = None,
    tag: str | None = None,
    skip: Annotated[int, Query(ge=0)] = 0,
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
) -> list[Note]:
    result = list(notes.values())
    if q:
        result = [n for n in result if q.lower() in f"{n.title} {n.text}".lower()]
    if tag:
        result = [n for n in result if tag in n.tags]
    return result[skip : skip + limit]


mijoz = TestClient(app)
for parametrlar in [{}, {"skip": 20}, {"skip": 500}, {"q": "non"}, {"tag": "uy", "limit": 2}, {"tag": "uy", "skip": 2, "limit": 2}, {"limit": 1000}, {"q": "n"}]:
    r = mijoz.get("/notes", params=parametrlar)
    print(parametrlar, "->", r.status_code, [n["id"] for n in r.json()] if r.status_code == 200 else r.json()["detail"][0]["msg"])''',
                "out": '''{} -> 200 [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
{'skip': 20} -> 200 [21, 22, 23, 24, 25, 26]
{'skip': 500} -> 200 []
{'q': 'non'} -> 200 [26]
{'tag': 'uy', 'limit': 2} -> 200 [5, 10]
{'tag': 'uy', 'skip': 2, 'limit': 2} -> 200 [15, 20]
{'limit': 1000} -> 422 Input should be less than or equal to 50
{'q': 'n'} -> 422 String should have at least 2 characters''',
                "lines": [(25, "`le=50` — yuqori chegara **majburiy**: aks holda kimdir `limit=100000000` yuborib serverni qiynaydi."),
                          (29, "Ikkala tomonni `lower()` — katta-kichik harf farqi yo'qoladi: `non` so'zi `NON` ni topdi."),
                          (32, "Avval filtr, **keyin** kesish. Teskari bo'lsa, filtr faqat bitta sahifa ichida qidirgan bo'lardi."),
                          (36, "Mavjud bo'lmagan sahifa (`skip=500`) — xato emas, bo'sh ro'yxat.")],
            }),
            ("p", "Sahifa raqamidan `skip` ni hisoblash: `skip = (sahifa − 1) × limit`. 3-sahifa, 10 tadan: `skip = 20`."),
            ("h3", "Jami nechta?"),
            ("p", "Frontend \"3-sahifa, jami 26 ta\" deb yozishi uchun umumiy son ham kerak. Ro'yxat o'rniga kichik obyekt qaytaramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI
from fastapi.testclient import TestClient
from pydantic import BaseModel


class Sahifa[T](BaseModel):
    items: list[T]
    total: int


class Note(BaseModel):
    id: int


app = FastAPI()
notes = [Note(id=i) for i in range(1, 27)]


@app.get("/notes")
async def list_notes(skip: int = 0, limit: int = 10) -> Sahifa[Note]:
    return Sahifa(items=notes[skip : skip + limit], total=len(notes))


r = TestClient(app).get("/notes", params={"skip": 20}).json()
print("jami:", r["total"], "| shu sahifada:", [n["id"] for n in r["items"]])
print("sahifalar soni:", -(-r["total"] // 10))''',
                "out": '''jami: 26 | shu sahifada: [21, 22, 23, 24, 25, 26]
sahifalar soni: 3''',
                "lines": [(6, "Umumiy (generic) model (82.2): `Sahifa[Note]`, `Sahifa[Kitob]` — istalgan ro'yxat uchun."),
                          (21, "`total` — **filtrdan keyingi**, lekin kesishdan oldingi son bo'lishi kerak."),
                          (26, "Yuqoriga yaxlitlab bo'lish hiylasi: 26 / 10 → 3 sahifa.")],
            }),
            ("summary", [
                "Filtr → kesish; `limit` da yuqori chegara.",
                "Qidiruvda ikkala tomonga `lower()`.",
                "Bo'sh natija — 200 va `[]`, 404 emas.",
                "Jami son uchun umumiy `Sahifa[T]` modeli.",
                "Keyingi dars: testlar va to'liq kod.",
            ]),
        ],
        "exercises": [
            ("5-sahifa, 20 tadan. `skip` nechaga teng?", ["80"]),
            ("`limit` uchun \"50 dan katta bo'lmasin\" sharti? (`Query(...)` ichida)", ["le=50", "le = 50"]),
        ],
        "quiz": [
            ("To'g'ri tartib?", ["Filtr, keyin kesish", "Kesish, keyin filtr", "Farqi yo'q", "Faqat kesish"], "Aks holda to'liq emas."),
            ("`limit` ga chegara nega?", ["Serverni himoya qilish", "Chiroy", "Hujjat", "CORS"], "Katta javob."),
            ("Hech narsa topilmasa?", ["200 va []", "404", "422", "204"], "Ro'yxat bo'sh."),
            ("`total` nima?", ["Filtrdan keyingi jami", "Sahifadagi son", "limit", "Baza hajmi"], "Kesishdan oldin."),
            ("`Sahifa[T]` foydasi?", ["Bir marta yozib, ko'p turda ishlatish", "Tezlik", "Xavfsizlik", "Kesh"], "Generic."),
        ],
    },
    {
        "id": "105.5",
        "title": "Testlar va to'liq kod",
        "body": [
            ("life", "Zavodda har mahsulot nazoratdan o'tadi. Lekin nazoratchining o'zi uxlab qolmaganini kim tekshiradi? Biz unga ataylab **buzuq** mahsulot beramiz."),
            ("p", "Quyida loyihaning to'liq `main.py` si va testlari. Misol haqiqiy `pytest` ni ishga tushiradi, keyin kodni besh joyda ataylab buzib, testlar buni sezadimi — tekshiradi:"),
            ("code", {
                "files": {"main.py": _MAIN, "test_main.py": _TEST},
                "code": '''import re
import subprocess
import sys
from pathlib import Path

ASL = Path("main.py").read_text(encoding="utf8")


def pytest() -> str:
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-q", "-p", "no:cacheprovider", "-W", "ignore"], capture_output=True, text=True, encoding="utf8")
    return re.sub(r" in .*", "", p.stdout.strip().splitlines()[-1])


print("asl kod:", pytest())
buzishlar = {
    "404 o'rniga 400": ("status_code=404", "status_code=400"),
    "null ruxsat": ("if v is None:", "if False:"),
    "exclude_unset yo'q": ("exclude_unset=True", "exclude_unset=False"),
    "registr farqi": ('f"{n.title} {n.text}".lower()', 'f"{n.title} {n.text}"'),
    "limit chegarasiz": ("ge=1, le=50", "ge=1"),
}
for nom, (eski, yangi) in buzishlar.items():
    assert eski in ASL
    Path("main.py").write_text(ASL.replace(eski, yangi), encoding="utf8")
    print(f"{nom}: {pytest()}")''',
                "out": '''asl kod: 10 passed
404 o'rniga 400: 2 failed, 8 passed
null ruxsat: 1 failed, 9 passed
exclude_unset yo'q: 1 failed, 9 passed
registr farqi: 1 failed, 9 passed
limit chegarasiz: 1 failed, 9 passed''',
                "lines": [(10, "`-B` — keshlangan `.pyc` ishlatilmasin: kodni tez-tez almashtiryapmiz."),
                          (14, "Asl kodda hammasi o'tishi kerak."),
                          (17, "Aynan 105.3 dagi xato — testimiz uni endi qo'riqlaydi."),
                          (25, "Har buzishda **kamida bitta** test yiqildi. Yiqilmagani bo'lsa — o'sha joy testsiz qolgan.")],
            }),
            ("p", "Testlardagi uch usulga e'tibor bering. `autouse=True` fixture har testdan oldin xotirani tozalaydi — testlar bir-biriga ta'sir qilmaydi. `parametrize` bitta testni to'rt xil noto'g'ri tana bilan yurgizadi. `yarat()` yordamchisi esa takrorni kamaytiradi."),
            ("idea", "Topilgan har bir xatoni **avval testga** aylantiring, keyin tuzating. Shunda u hech qachon jimgina qaytib kelmaydi."),
            ("steps", [
                "`fastapi dev main.py` — server ishga tushsin, `/docs` ni oching.",
                "`POST /notes` → 201, `GET /notes` → ro'yxat, `PATCH`, `DELETE` → 204.",
                "`PATCH {\"title\": null}` → 422 ekanini tekshiring.",
                "`pytest -q` — hamma test o'tsin.",
            ]),
            ("summary", [
                "`pytest` + `TestClient` — server ko'tarmasdan to'liq tekshiruv.",
                "Har testdan oldin xotira tozalanadi.",
                "Testni tekshirish: kodni buzing — test yiqilsin.",
                "Keyingi dars: loyihani kengaytirish.",
            ]),
        ],
        "exercises": [
            ("Bitta testni bir necha qiymat bilan yurgizuvchi pytest belgisi? (`@pytest.mark....`)", ["parametrize", "pytest.mark.parametrize", "@pytest.mark.parametrize"]),
            ("Har testda o'zi ishlaydigan fixture parametri? (`...=True`)", ["autouse", "autouse=True"]),
        ],
        "quiz": [
            ("Kod buzildi, testlar o'tdi. Bu nimani bildiradi?", ["O'sha joy testsiz", "Kod yaxshi", "pytest buzuq", "Hammasi joyida"], "Bo'shliq."),
            ("Nega har testdan oldin xotira tozalanadi?", ["Testlar mustaqil bo'lsin", "Tezlik", "Xotira tejash", "Majburiy"], "Tartibga bog'liq emas."),
            ("Xato topildi. Birinchi qadam?", ["Uni ko'rsatadigan test yozish", "Darhol tuzatish", "Log o'chirish", "Serverni qayta yoqish"], "Keyin tuzatish."),
            ("`TestClient` server kerakmi?", ["Yo'q", "Ha, uvicorn", "Ha, Docker", "Ha, nginx"], "Ichki chaqiruv."),
            ("Muvaffaqiyatli POST testida nima tekshiriladi?", ["Status va saqlangan natija", "Faqat status", "Faqat vaqt", "Faqat header"], "Ikkalasi."),
        ],
    },
    {
        "id": "105.6",
        "title": "Kengaytirish: axlat qutisi va faylga saqlash",
        "body": [
            ("p", "Ilova tayyor. Endi ikki haqiqiy ehtiyojni qo'shamiz: tasodifan o'chirilganni **qaytarish** va server o'chganda ma'lumotni **yo'qotmaslik**."),
            ("h3", "Axlat qutisi (yumshoq o'chirish)"),
            ("code", {
                "code": '''from datetime import datetime, timezone

from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field


class Note(BaseModel):
    id: int
    title: str
    deleted_at: datetime | None = Field(default=None, exclude=True)


app = FastAPI()
notes = {1: Note(id=1, title="Non olish"), 2: Note(id=2, title="Dars")}


def tirik(note_id: int) -> Note:
    note = notes.get(note_id)
    if note is None or note.deleted_at:
        raise HTTPException(status_code=404, detail="Eslatma topilmadi")
    return note


@app.get("/notes")
async def list_notes() -> list[Note]:
    return [n for n in notes.values() if not n.deleted_at]


@app.get("/notes/{note_id}")
async def read_note(note_id: int) -> Note:
    return tirik(note_id)


@app.delete("/notes/{note_id}", status_code=204)
async def delete_note(note_id: int) -> None:
    tirik(note_id).deleted_at = datetime.now(timezone.utc)


@app.post("/notes/{note_id}/restore")
async def restore_note(note_id: int) -> Note:
    note = notes.get(note_id)
    if note is None or not note.deleted_at:
        raise HTTPException(status_code=404, detail="Axlat qutisida bunday eslatma yo'q")
    note.deleted_at = None
    return note


mijoz = TestClient(app)
print("o'chirish:", mijoz.delete("/notes/1").status_code, "| yana:", mijoz.delete("/notes/1").status_code)
print("ochish:", mijoz.get("/notes/1").status_code, "| ro'yxat:", mijoz.get("/notes").json())
print("qaytarish:", mijoz.post("/notes/1/restore").json(), "| tirikni qaytarish:", mijoz.post("/notes/2/restore").status_code)
print("ro'yxat:", [n["id"] for n in mijoz.get("/notes").json()])''',
                "out": '''o'chirish: 204 | yana: 404
ochish: 404 | ro'yxat: [{'id': 2, 'title': 'Dars'}]
qaytarish: {'id': 1, 'title': 'Non olish'} | tirikni qaytarish: 404
ro'yxat: [1, 2]''',
                "lines": [(11, "`deleted` degan bool o'rniga **vaqt**: keyin \"30 kundan eskisini butunlay o'chirish\" oson. `exclude=True` — javobda ko'rinmaydi."),
                          (20, "Tekshiruv bitta joyda: o'chirilgan eslatma hamma endpoint uchun \"yo'q\"."),
                          (27, "Eng ko'p unutiladigan joy — ro'yxat va qidiruvdan ham yashirish.")],
            }),
            ("h3", "Faylga saqlash"),
            ("p", "Xotirani diskka yozamiz. Faylni to'g'ridan-to'g'ri ustidan yozish xavfli: yozish o'rtasida elektr o'chsa, fayl **yarimta** qoladi. Yechim — yangi faylga yozib, tayyor bo'lgach almashtirish:"),
            ("code", {
                "code": '''import os
from pathlib import Path

from pydantic import BaseModel, TypeAdapter


class Note(BaseModel):
    id: int
    title: str
    tags: list[str] = []


qolip = TypeAdapter(dict[int, Note])
FAYL = Path("notes.json")


def saqla(notes: dict[int, Note]) -> None:
    vaqtinchalik = FAYL.with_suffix(".tmp")
    with open(vaqtinchalik, "wb") as f:
        f.write(qolip.dump_json(notes, indent=1))
        f.flush()
        os.fsync(f.fileno())
    os.replace(vaqtinchalik, FAYL)


def yukla() -> dict[int, Note]:
    return qolip.validate_json(FAYL.read_bytes()) if FAYL.exists() else {}


print("birinchi ishga tushish:", yukla())
saqla({1: Note(id=1, title="Non olish", tags=["uy"]), 7: Note(id=7, title="O'qish")})
notes = yukla()
print("qayta yoqildi:", notes)
print("keyingi raqam:", max(notes, default=0) + 1)
print("qoldiq fayl:", Path("notes.tmp").exists())''',
                "out": '''birinchi ishga tushish: {}
qayta yoqildi: {1: Note(id=1, title='Non olish', tags=['uy']), 7: Note(id=7, title="O'qish", tags=[])}
keyingi raqam: 8
qoldiq fayl: False''',
                "lines": [(13, "`TypeAdapter` — model bo'lmagan turlarni (bu yerda lug'at) JSON'ga o'giradi va qaytadan tekshirib o'qiydi. JSON kaliti matn, lekin u yana `int` ga aylanadi."),
                          (22, "`fsync` — ma'lumot haqiqatan diskka tushsin, operatsion tizim xotirasida qolib ketmasin."),
                          (23, "`os.replace` — bir lahzada almashtirish: o'quvchi yo eskisini, yo yangisini to'liq ko'radi."),
                          (34, "Qayta yoqilganda `next_id` ni eng katta raqamdan davom ettiramiz — 1 dan boshlasak, eski eslatma ustidan yozilardi.")],
            }),
            ("warn", "Bitta faylga saqlash — kichik, bitta jarayonli ilova uchun. Ikki worker bir faylga yozsa, oxirgisi boshqasining o'zgarishini o'chirib yuboradi. Shuning uchun 2-loyihada **baza** ishlatamiz."),
            ("list", [
                "**Oson:** `color: Literal[\"sariq\", \"yashil\"] = \"sariq\"` maydonini qo'shing — qaysi modellar o'zgaradi?",
                "**O'rta:** `updated_at` — PATCH'da to'ldiring; bir xil sarlavhaga 409 qaytaring.",
                "**Qiyin:** 30 kundan eski axlatni butunlay o'chiradigan fon vazifasi (lifespan ichida, 72-mavzu).",
            ]),
            ("summary", [
                "Yumshoq o'chirish: `deleted_at` vaqti; hamma o'qishda yashiring.",
                "Faylni xavfsiz yozish: vaqtinchalik fayl + `fsync` + `os.replace`.",
                "Fayl va xotira — bitta jarayon uchun; keyin baza.",
                "Keyingi mavzu: 2-loyiha — kutubxona API (SQLModel).",
            ]),
        ],
        "exercises": [
            ("Faylni bir lahzada almashtiruvchi funksiya? (`os....`)", ["replace", "os.replace"]),
            ("Model maydonini javobdan yashiruvchi `Field` parametri? (`...=True`)", ["exclude", "exclude=True"]),
        ],
        "quiz": [
            ("Nega `deleted_at` vaqti bool'dan yaxshi?", ["Qachon o'chirilgani ham bilinadi", "Tezroq", "Kam joy", "Majburiy"], "Tozalash oson."),
            ("Yumshoq o'chirishda ko'p unutiladigan joy?", ["Ro'yxat va qidiruv", "POST", "/docs", "404"], "Yashirish kerak."),
            ("Faylni to'g'ridan-to'g'ri yozish xavfi?", ["Yarimta qolishi mumkin", "Sekin", "Xato beradi", "Katta bo'ladi"], "Uzilish."),
            ("Ikki worker bitta JSON faylga yozsa?", ["O'zgarish yo'qolishi mumkin", "Birlashadi", "Xato chiqadi", "Tezlashadi"], "Oxirgisi qoladi."),
            ("JSON'dagi `\"1\"` kaliti `dict[int, Note]` da?", ["1 (int) bo'ladi", "Matn qoladi", "Xato", "Yo'qoladi"], "TypeAdapter."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihani o'z kompyuteringizda to'liq yozing va `pytest` ni o'tkazing.",
    "2) `Sahifa[Note]` ni asosiy loyihaga qo'shing, testlarni moslang.",
    "3) Sarlavhadagi bo'sh joylarni kesing: `\"   \"` sarlavha 422 bersin (`StringConstraints(strip_whitespace=True)`).",
    "4) Axlat qutisini testlang va kodni uch joyda buzib, testlar sezishini ko'rsating.",
]

EXTRA = [
    ("CRUD — bu?", ["Create, Read, Update, Delete", "Copy, Run, Use, Drop", "Code, Review, Update, Deploy", "Create, Route, Upload, Delete"], "To'rt harakat."),
    ("PATCH'da `null` xavfi?", ["model_copy tekshirmay saqlaydi", "Server to'xtaydi", "404", "Xavf yo'q"], "29.3."),
    ("Filtr va sahifalash tartibi?", ["Filtr → kesish", "Kesish → filtr", "Bir vaqtda", "Farqi yo'q"], "To'liq natija."),
    ("Test yaxshi ekanini qanday bilamiz?", ["Kodni buzsak yiqiladi", "Har doim o'tadi", "Uzun", "Tez"], "Mutatsiya."),
    ("Faylni xavfsiz almashtirish?", ["tmp + os.replace", "open('w')", "append", "copy"], "Bir lahzada."),
]
