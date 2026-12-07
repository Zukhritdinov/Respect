"""107-mavzu: 3-loyiha — Blog + JWT.

STYLE = 2: qayta yozilgan. Eski yakuniy kodda topilgan va tuzatilgan xatolar: SQLModel Field'dagi `regex=` hech narsani tekshirmasdi
(`ab!` nomi o'tardi); `PATCH {"title": null}` -> 500; parallel ro'yxatdan o'tish -> 500; standart maxfiy kalit; qoralama borligi 403 orqali
bilinib qolardi (darsning o'zida 404 deyilgan edi); `ALI` va `ali` ikki xil odam edi. Yakuniy kod: loyihalar/107/.
"""
from pathlib import Path

STYLE = 2

_D = Path(__file__).resolve().parent / "loyihalar" / "107"
_MAIN = (_D / "main.py").read_text(encoding="utf8")
_TEST = (_D / "test_main.py").read_text(encoding="utf8")

TOPIC = {
    "id": 107,
    "group": "17-qism: Amaliy loyihalar",
    "title": "3-loyiha: Blog va JWT",
    "emoji": "✍️",
    "description": "Ro'yxatdan o'tish, parol xeshi, JWT, egalik tekshiruvi va qoralamalar. 401, 403 va 404 ni to'g'ri tanlash, soxta tokenlar va xavfsizlik testlari.",
}

LESSONS = [
    {
        "id": "107.1",
        "title": "Reja: kim nimani qila oladi?",
        "body": [
            ("life", "Mehmonxonada resepshn hujjatingizni tekshiradi (**kimsiz?** — autentifikatsiya), kalit karta esa faqat o'z xonangizni ochadi (**nimaga ruxsat?** — avtorizatsiya). Qo'shni xonaga kirib bo'lmaydi."),
            ("p", "Kod yozishdan oldin ruxsatlar jadvalini tuzamiz. Bu jadval keyin **testlar ro'yxatiga** aylanadi:"),
            ("table", [
                ["Amal", "Mehmon", "Kirgan odam", "Post muallifi"],
                ["Chop etilgan postni o'qish", "200", "200", "200"],
                ["Post yozish", "401", "201", "201"],
                ["Chop etilgan postni tahrirlash", "401", "403", "200"],
                ["**Qoralama**ni ochish yoki tahrirlash", "404 / 401", "**404**", "tahrir — 200"],
                ["Izoh yozish", "401", "201", "201"],
            ]),
            ("p", "Eng nozik qator — qoralama. Boshqaning qoralamasiga 403 (\"sizniki emas\") qaytarsak, hujumchi raqamlarni birma-bir sinab, **qaysi qoralamalar borligini** bilib oladi. Solishtiramiz:"),
            ("code", {
                "code": '''from fastapi import FastAPI, HTTPException
from fastapi.testclient import TestClient

postlar = {1: {"muallif": "ali", "chop": True}, 2: {"muallif": "ali", "chop": False}}
app = FastAPI()


@app.patch("/sodda/{pid}")
def sodda(pid: int, kim: str):
    post = postlar.get(pid)
    if post is None:
        raise HTTPException(status_code=404)
    if post["muallif"] != kim:
        raise HTTPException(status_code=403)


@app.patch("/togri/{pid}")
def togri(pid: int, kim: str):
    post = postlar.get(pid)
    if post is None or (post["muallif"] != kim and not post["chop"]):
        raise HTTPException(status_code=404)
    if post["muallif"] != kim:
        raise HTTPException(status_code=403)


mijoz = TestClient(app)
for yol in ["sodda", "togri"]:
    print(yol, {f"post {pid}": mijoz.patch(f"/{yol}/{pid}", params={"kim": "vali"}).status_code for pid in [1, 2, 3]})''',
                "out": '''sodda {'post 1': 403, 'post 2': 403, 'post 3': 404}
togri {'post 1': 403, 'post 2': 404, 'post 3': 404}''',
                "lines": [(13, "2-post qoralama: 403 — \"bor, lekin sizniki emas\" degan ma'lumot sizdi. 3-post esa 404. Hujumchi farqni ko'radi."),
                          (20, "Ko'rishga ham haqqi yo'q odam uchun post **umuman yo'q**: 404."),
                          (28, "Endi qoralama (2) va yo'q post (3) bir xil ko'rinadi. Bu misolda kimligi oddiy parametr; loyihada u tokendan olinadi.")],
            }),
            ("table", [
                ["Kod", "Qachon"],
                ["401", "Kim ekani noma'lum: token yo'q, eskirgan, soxta"],
                ["403", "Kimligi ma'lum, resursni **ko'ra oladi**, lekin bu amalga haqqi yo'q"],
                ["404", "Resurs yo'q yoki uning borligini bilishga ham haqqi yo'q"],
                ["409", "So'rov to'g'ri, lekin holat bilan to'qnashdi: nom band"],
            ]),
            ("summary", [
                "Avval ruxsatlar jadvali, keyin kod; jadval — testlar ro'yxati.",
                "Autentifikatsiya — kimsiz, avtorizatsiya — nimaga ruxsat.",
                "Yashirin resurs — 404, ko'rinadigan, lekin begona — 403.",
                "Keyingi dars: ro'yxatdan o'tish.",
            ]),
        ],
        "exercises": [
            ("Boshqaning qoralamasini so'raganda qaysi kod qaytadi?", ["404"]),
            ("Foydalanuvchi nomi band bo'lsa?", ["409"]),
        ],
        "quiz": [
            ("Avtorizatsiya savoli?", ["Nimaga ruxsat?", "Kimsiz?", "Qachon?", "Qayerdan?"], "Ruxsat."),
            ("Qoralamaga 403 berish xavfi?", ["Borligini bildirib qo'yadi", "Sekin", "Xavf yo'q", "CORS"], "Ma'lumot sizishi."),
            ("Muddati o'tgan token?", ["401", "403", "404", "409"], "Kimligi noma'lum."),
            ("Chop etilgan begona postni tahrirlash?", ["403", "401", "200", "422"], "Ko'radi, lekin haqqi yo'q."),
            ("Ruxsatlar jadvali nimaga aylanadi?", ["Testlarga", "Logga", "Bazaga", "README'ga"], "Har katak — test."),
        ],
    },
    {
        "id": "107.2",
        "title": "Ro'yxatdan o'tish va ishlamagan regex",
        "body": [
            ("p", "Foydalanuvchi nomida faqat harf, raqam va `_` bo'lsin. Avvalgi darsimizda bu qoida SQLModel'ning `Field(regex=...)` parametri bilan yozilgan edi — va **umuman ishlamagan**. Tekshirib ko'ramiz:"),
            ("code", {
                "code": '''from typing import Annotated

from pydantic import BaseModel, StringConstraints, ValidationError
from sqlmodel import Field, SQLModel


class Sodda(SQLModel):
    username: str = Field(min_length=3, max_length=30, regex="^[a-zA-Z0-9_]+$")


class Togri(BaseModel):
    username: Annotated[str, StringConstraints(min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_]+$", to_lower=True)]


for model in [Sodda, Togri]:
    for nom in ["ali_99", "ab!", "ali vali", "ALI"]:
        try:
            print(model.__name__, repr(nom), "-> o'tdi:", model.model_validate({"username": nom}).username)
        except ValidationError as e:
            print(model.__name__, repr(nom), "->", e.errors()[0]["type"])''',
                "out": '''Sodda 'ali_99' -> o'tdi: ali_99
Sodda 'ab!' -> o'tdi: ab!
Sodda 'ali vali' -> o'tdi: ali vali
Sodda 'ALI' -> o'tdi: ALI
Togri 'ali_99' -> o'tdi: ali_99
Togri 'ab!' -> string_pattern_mismatch
Togri 'ali vali' -> string_pattern_mismatch
Togri 'ALI' -> o'tdi: ali''',
                "lines": [(8, "`min_length` ishlaydi, `regex` esa jimgina e'tiborsiz qoldi: `ab!` va bo'sh joyli nom o'tib ketdi (SQLModel 0.0.48 da tekshirilgan)."),
                          (12, "So'rov modellarini oddiy Pydantic'da yozamiz; parametr nomi — `pattern`."),
                          (18, "`to_lower` — `ALI` va `ali` bitta nom. Aks holda kimdir `Admin` deb ro'yxatdan o'tib, `admin` bo'lib ko'rinardi.")],
            }),
            ("warn", "Xato bermagan qoida — ishlagan qoida degani emas. Har bir cheklovga **rad etilishi kerak bo'lgan** qiymat bilan test yozing."),
            ("h3", "Ikki kishi bir vaqtda bir xil nomni oldi"),
            ("p", "\"Avval tekshir, keyin yoz\" — 106.3 dagi o'sha poyga. Bazadagi `UNIQUE` cheklovi ikkinchisini to'xtatadi, lekin uni ushlamasak 500 bo'ladi. Shuning uchun oldindan tekshirmaymiz: yozamiz va xatoni ushlaymiz:"),
            ("code", {
                "code": '''import threading
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException
from fastapi.testclient import TestClient
from sqlalchemy.exc import IntegrityError
from sqlmodel import Field, Session, SQLModel, create_engine, select


class User(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    username: str = Field(unique=True)


engine = create_engine("sqlite:///blog.db")
SQLModel.metadata.create_all(engine)
tosiq = threading.Barrier(2)


def get_session():
    with Session(engine) as s:
        yield s


app = FastAPI()
SessionDep = Annotated[Session, Depends(get_session)]


@app.post("/sodda/{nom}", status_code=201)
def sodda(nom: str, s: SessionDep):
    bor = s.exec(select(User).where(User.username == nom)).first()
    tosiq.wait()
    if bor:
        raise HTTPException(status_code=409)
    s.add(User(username=nom))
    s.commit()


@app.post("/togri/{nom}", status_code=201)
def togri(nom: str, s: SessionDep):
    tosiq.wait()
    s.add(User(username=nom))
    try:
        s.commit()
    except IntegrityError:
        s.rollback()
        raise HTTPException(status_code=409, detail="Bu foydalanuvchi nomi band")


mijoz = TestClient(app, raise_server_exceptions=False)
for yol in ["/sodda/ali", "/togri/vali"]:
    kodlar = []
    oqimlar = [threading.Thread(target=lambda: kodlar.append(mijoz.post(yol).status_code)) for _ in range(2)]
    [o.start() for o in oqimlar]
    [o.join() for o in oqimlar]
    print(yol, sorted(kodlar))
engine.dispose()''',
                "out": '''/sodda/ali [201, 500]
/togri/vali [201, 409]''',
                "lines": [(12, "`unique=True` — oxirgi himoya chizig'i bazada."),
                          (32, "Ikkala so'rov ham \"nom bo'sh\" degan javobni oldi."),
                          (44, "Yagona ishonchli tekshiruv — bazaning o'zi. Xatoni 409 ga aylantiramiz."),
                          (45, "Xatodan keyin sessiyani davom ettirish uchun `rollback` shart.")],
            }),
            ("summary", [
                "SQLModel `Field(regex=...)` tekshirmadi — Pydantic `pattern` ishlating va testlang.",
                "Nomni kichik harfga o'tkazing (`to_lower`).",
                "Noyoblik: `unique=True` + `IntegrityError` → 409.",
                "Keyingi dars: parol va login.",
            ]),
        ],
        "exercises": [
            ("Pydantic'da regex parametri nomi?", ["pattern"]),
            ("`UNIQUE` buzilganda SQLAlchemy istisnosi?", ["IntegrityError"]),
        ],
        "quiz": [
            ("SQLModel `Field(regex=...)` tekshirilgan versiyada?", ["E'tiborsiz qoldi", "Ishladi", "Xato berdi", "Sekin ishladi"], "Testlab bilindi."),
            ("Noyoblikning ishonchli kafolati?", ["Bazadagi UNIQUE", "if select(...)", "Frontend", "asyncio"], "Poyga."),
            ("`IntegrityError` dan keyin?", ["rollback", "commit", "Hech narsa", "Serverni yoqish"], "Sessiya xato holatda."),
            ("Nega `to_lower`?", ["Admin/admin chalkashmasin", "Chiroy", "Tezlik", "SQL talabi"], "Taqlid."),
            ("Cheklovni qanday tekshirasiz?", ["Rad etilishi kerak qiymat bilan", "Ko'z bilan", "To'g'ri qiymat bilan", "Docs'ga qarab"], "Salbiy test."),
        ],
    },
    {
        "id": "107.3",
        "title": "Parolni saqlash va login",
        "body": [
            ("p", "Parol bazaga **hech qachon** ochiq yozilmaydi — faqat xesh (38.2). Kirishda esa ikki narsa bir xil bo'lishi kerak: **javob matni** va **javob vaqti**. Aks holda hujumchi qaysi nomlar borligini bilib oladi:"),
            ("code", {
                "code": '''import time
from statistics import median

from pwdlib import PasswordHash

ph = PasswordHash.recommended()
bazada = {"ali": ph.hash("parol1234")}
SOXTA = ph.hash("hech-kimning-paroli")


def sodda(nom: str, parol: str) -> bool:
    return nom in bazada and ph.verify(parol, bazada[nom])


def togri(nom: str, parol: str) -> bool:
    ok = ph.verify(parol, bazada.get(nom, SOXTA))
    return nom in bazada and ok


def vaqt(f, nom: str) -> float:
    natija = []
    for _ in range(5):
        boshi = time.perf_counter()
        f(nom, "xato")
        natija.append(time.perf_counter() - boshi)
    return median(natija)


print("xesh:", bazada["ali"][:30], "...")
print("bir xil parol, ikki xesh bir xilmi:", ph.hash("a") == ph.hash("a"))
for f in [sodda, togri]:
    print(f.__name__, "| yo'q nom ancha tez javob beradimi:", vaqt(f, "yoq") < vaqt(f, "ali") / 3)
print(togri("ali", "parol1234"), togri("ali", "xato"), togri("yoq", "hech-kimning-paroli"))''',
                "out": '''xesh: $argon2id$v=19$m=65536,t=3,p=4 ...
bir xil parol, ikki xesh bir xilmi: False
sodda | yo'q nom ancha tez javob beradimi: True
togri | yo'q nom ancha tez javob beradimi: False
True False False''',
                "lines": [(12, "Nom yo'q bo'lsa darhol `False` — sekin Argon2 ishlamaydi. Vaqt farqi nomning bor-yo'qligini aytib qo'yadi."),
                          (16, "Nom yo'q bo'lsa ham soxta xesh bilan tekshiramiz: vaqt deyarli bir xil."),
                          (30, "Har xeshga tasodifiy **tuz** qo'shiladi: bir xil parol — turli xesh."),
                          (33, "Soxta xeshning paroli tasodifan topilsa ham, nom yo'qligi uchun baribir `False`.")],
            }),
            ("p", "Login endpoint'i `OAuth2PasswordRequestForm` (forma, JSON emas) qabul qiladi. Javob ikkala xatoda bir xil: 401 va \"Login yoki parol noto'g'ri\". Yakuniy kodda u `def` bilan yozilgan — Argon2 ataylab sekin va `async def` ichida butun serverni to'xtatib turardi (2.7)."),
            ("warn", "Parolni topish urinishlarini **cheklash** ham kerak (masalan, 5 xato urinishdan keyin kutish). Bu loyihada yo'q: odatda Redis yoki proksi (nginx) darajasida qilinadi."),
            ("tip", "Parolga eng kami 8 belgi, ko'pi 100 (juda uzun parolni xeshlash ham server resursini yeydi). Murakkab qoidalar (\"1 ta katta harf...\") o'rniga uzunroq parolga ruxsat bering."),
            ("summary", [
                "Faqat xesh saqlanadi; har xeshda o'z tuzi.",
                "Nom yo'q bo'lsa ham soxta xesh tekshiriladi.",
                "Xato matni bir xil: \"Login yoki parol noto'g'ri\".",
                "Sekin xesh — `def` endpoint'da.",
                "Keyingi dars: JWT va joriy foydalanuvchi.",
            ]),
        ],
        "exercises": [
            ("`PasswordHash.recommended()` qaysi algoritmni ishlatadi?", ["Argon2", "argon2id", "argon2"]),
            ("Login formasi klassi?", ["OAuth2PasswordRequestForm"]),
        ],
        "quiz": [
            ("Nega soxta xesh tekshiriladi?", ["Javob vaqti nomni oshkor qilmasin", "Tezlik", "Majburiy", "Test uchun"], "Vaqt hujumi."),
            ("Bir xil parolning ikki xeshi?", ["Har xil", "Bir xil", "Bo'sh", "Tasodifan bir xil"], "Tuz."),
            ("Login xatosi matni?", ["Bir xil, umumiy", "\"Nom yo'q\"", "\"Parol xato\"", "Bo'sh"], "Farqlanmasin."),
            ("Argon2 `async def` ichida?", ["Serverni to'xtatib turadi", "Tezroq", "Xato", "Farqi yo'q"], "Bloklovchi ish."),
            ("Urinishlarni cheklash qayerda qulay?", ["Redis/proksi", "CSS", "Model", "OpenAPI"], "Umumiy sanoq."),
        ],
    },
    {
        "id": "107.4",
        "title": "JWT: soxta tokenlarni rad etish",
        "body": [
            ("p", "Token ichida faqat foydalanuvchi raqami (`sub`) va muddat (`exp`) bor (39-mavzu). Uni **hamma o'qiy oladi**, lekin kalitsiz o'zgartira olmaydi. Hujumchi nimalarni sinab ko'rishi mumkin? Hammasini o'zimiz sinaymiz:"),
            ("code", {
                "code": '''import jwt

KALIT = "juda-uzun-va-maxfiy-kalit-kamida-32-belgi"
KELAJAK = 9_999_999_999


def kim(token: str) -> str:
    try:
        payload = jwt.decode(token, KALIT, algorithms=["HS256"], options={"require": ["sub", "exp"]})
        return f"foydalanuvchi {int(payload['sub'])}"
    except (jwt.InvalidTokenError, ValueError) as e:
        return f"401 ({type(e).__name__})"


togri = jwt.encode({"sub": "1", "exp": KELAJAK}, KALIT, algorithm="HS256")
bosh, tana, imzo = togri.split(".")
boshqa_tana = jwt.encode({"sub": "2", "exp": KELAJAK}, KALIT, algorithm="HS256").split(".")[1]
sinovlar = {
    "to'g'ri": togri,
    "muddati o'tgan": jwt.encode({"sub": "1", "exp": 1}, KALIT, algorithm="HS256"),
    "boshqa kalit": jwt.encode({"sub": "1", "exp": KELAJAK}, "hujumchining-uzun-kaliti-32-belgidan-kop", algorithm="HS256"),
    "ichi almashtirilgan": f"{bosh}.{boshqa_tana}.{imzo}",
    "imzosiz (alg=none)": jwt.encode({"sub": "1", "exp": KELAJAK}, None, algorithm="none"),
    "muddatsiz": jwt.encode({"sub": "1"}, KALIT, algorithm="HS256"),
    "sub son emas": jwt.encode({"sub": "admin", "exp": KELAJAK}, KALIT, algorithm="HS256"),
}
for nom, t in sinovlar.items():
    print(f"{nom}: {kim(t)}")
print("kalitsiz ham o'qiladi:", jwt.decode(togri, options={"verify_signature": False}))''',
                "out": '''to'g'ri: foydalanuvchi 1
muddati o'tgan: 401 (ExpiredSignatureError)
boshqa kalit: 401 (InvalidSignatureError)
ichi almashtirilgan: 401 (InvalidSignatureError)
imzosiz (alg=none): 401 (InvalidAlgorithmError)
muddatsiz: 401 (MissingRequiredClaimError)
sub son emas: 401 (ValueError)
kalitsiz ham o'qiladi: {'sub': '1', 'exp': 9999999999}''',
                "lines": [(9, "`algorithms` — ro'yxatni **server** belgilaydi: shuning uchun `alg=none` hiylasi ishlamaydi. `require` — muddatsiz token ham rad etiladi."),
                          (11, "`ValueError` — `int(\"admin\")` uchun. Ushlamasak, soxta token 500 berardi."),
                          (22, "Boshqa tokenning tanasi qo'yildi — imzo mos kelmaydi."),
                          (29, "Token shifrlanmagan! Ichiga parol yoki shaxsiy ma'lumot yozmang.")],
            }),
            ("p", "Token to'g'ri bo'lsa ham foydalanuvchi **o'chirilgan** bo'lishi mumkin — shuning uchun `get_current_user` uni bazadan qayta o'qiydi va topilmasa 401 qaytaradi."),
            ("h3", "Maxfiy kalit: standart qiymat bo'lmasin"),
            ("p", "`os.getenv(\"SECRET_KEY\", \"dev-secret\")` — xavfli: serverda o'zgaruvchini unutsangiz, ilova **ishlayveradi**, kaliti esa GitHub'da yotadi. Kalitsiz ilova umuman ishga tushmasin (78-mavzu):"),
            ("code", {
                "code": '''from pydantic import Field, SecretStr, ValidationError
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    secret_key: SecretStr = Field(min_length=32)


for qiymat in [{}, {"secret_key": "qisqa"}, {"secret_key": "x" * 40}]:
    try:
        s = Settings(**qiymat)
        print("ishga tushdi:", s)
    except ValidationError as e:
        print("to'xtadi:", e.errors()[0]["type"])''',
                "out": '''to'xtadi: missing
to'xtadi: too_short
ishga tushdi: secret_key=SecretStr('**********')''',
                "lines": [(6, "Standart qiymat yo'q — majburiy. `SecretStr` — logga tushsa ham yulduzcha ko'rinadi."),
                          (9, "Misolda qiymat to'g'ridan-to'g'ri berildi; haqiqatda `SECRET_KEY` muhit o'zgaruvchisidan yoki `.env` dan o'qiladi."),
                          (14, "Server ishga tushishda to'xtagani — yaxshi: xatoni siz ko'rasiz, hujumchi emas.")],
            }),
            ("shell", "python -c \"import secrets; print('SECRET_KEY=' + secrets.token_urlsafe(48))\""),
            ("tip", "Chiqqan qatorni `.env` ga qo'ying va `.env` ni `.gitignore` ga yozing."),
            ("summary", [
                "`algorithms=[...]` va `require=[\"sub\", \"exp\"]` — majburiy.",
                "Har qanday buzuq token — 401, 500 emas.",
                "Foydalanuvchini har so'rovda bazadan tekshiring.",
                "Maxfiy kalitga standart qiymat bermang.",
                "Keyingi dars: postlar va egalik.",
            ]),
        ],
        "exercises": [
            ("Tokenda foydalanuvchi raqami saqlanadigan maydon?", ["sub"]),
            ("Maxfiy qiymatni logda yashiruvchi Pydantic turi?", ["SecretStr"]),
        ],
        "quiz": [
            ("JWT ichini kalitsiz o'qish mumkinmi?", ["Ha", "Yo'q", "Faqat server", "Faqat HS256"], "Imzo, shifr emas."),
            ("`alg=none` hiylasidan nima himoya qiladi?", ["algorithms ro'yxati", "exp", "HTTPS", "CORS"], "Server belgilaydi."),
            ("`sub` son emas bo'lsa va ushlanmasa?", ["500", "401", "200", "404"], "int() xatosi."),
            ("`SECRET_KEY` unutilsa yaxshi xatti-harakat?", ["Ilova ishga tushmaydi", "Standart kalit", "Tasodifiy kalit har so'rovda", "Ogohlantirish"], "Darhol bilinsin."),
            ("Token to'g'ri, foydalanuvchi o'chirilgan?", ["401", "200", "500", "409"], "Bazadan tekshiriladi."),
        ],
    },
    {
        "id": "107.5",
        "title": "Postlar: egalikni bog'liqlikka chiqarish",
        "body": [
            ("p", "Egalik tekshiruvi har endpoint'da qo'lda yozilsa, bir kuni bittasida **unutiladi**. Uni bog'liqlikka chiqaramiz: endpoint `OwnPost` ni so'rasa, qo'liga faqat **o'ziniki** bo'lgan post tegadi:"),
            ("code", {
                "code": '''from typing import Annotated

from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel


class PostCreate(BaseModel):
    title: str
    published: bool = False


class Post(PostCreate):
    id: int
    author: str


app = FastAPI()
postlar: dict[int, Post] = {}


def joriy(x_kim: Annotated[str | None, Header()] = None) -> str:
    if x_kim is None:
        raise HTTPException(status_code=401)
    return x_kim


CurrentUser = Annotated[str, Depends(joriy)]


def get_own(post_id: int, user: CurrentUser) -> Post:
    post = postlar.get(post_id)
    if post is None or (post.author != user and not post.published):
        raise HTTPException(status_code=404, detail="Post topilmadi")
    if post.author != user:
        raise HTTPException(status_code=403, detail="Bu post sizniki emas")
    return post


OwnPost = Annotated[Post, Depends(get_own)]


@app.post("/posts", status_code=201)
def create_post(data: PostCreate, user: CurrentUser) -> Post:
    post = Post(**data.model_dump(), id=len(postlar) + 1, author=user)
    postlar[post.id] = post
    return post


@app.patch("/posts/{post_id}/publish")
def publish(post: OwnPost) -> Post:
    post.published = True
    return post


@app.delete("/posts/{post_id}", status_code=204)
def delete_post(post: OwnPost) -> None:
    del postlar[post.id]


mijoz = TestClient(app)
ali, vali = {"X-Kim": "ali"}, {"X-Kim": "vali"}
r = mijoz.post("/posts", json={"title": "Salom", "author": "admin", "id": 500}, headers=ali)
print(r.json())
for nom, h in [("tokensiz", {}), ("begona", vali), ("muallif", ali), ("begona, chop etilgach", vali)]:
    r = mijoz.patch("/posts/1/publish", headers=h)
    print(f"{nom}: {r.status_code}")
print("o'chirish begona:", mijoz.delete("/posts/1", headers=vali).status_code, "| muallif:", mijoz.delete("/posts/1", headers=ali).status_code)''',
                "out": '''{'title': 'Salom', 'published': False, 'id': 1, 'author': 'ali'}
tokensiz: 401
begona: 404
muallif: 200
begona, chop etilgach: 403
o'chirish begona: 403 | muallif: 204''',
                "lines": [(22, "O'rinbosar: haqiqiy loyihada bu JWT tekshiruvi (107.4). Soddalik uchun header — **haqiqatda bunday qilmang**."),
                          (33, "Begona qoralama — 404 (107.1)."),
                          (40, "Endpoint parametrida `OwnPost` — tekshiruvni unutib bo'lmaydi."),
                          (45, "`author` **tokendan** olinadi. Mijoz yuborgan `author` va `id` modelda yo'q — tashlab yuborildi."),
                          (65, "Mijoz o'zini \"admin\" deb yozmoqchi edi. Natijada muallif baribir `ali`.")],
            }),
            ("warn", "**Eng ko'p uchraydigan xavfsizlik xatolaridan biri** — raqamni almashtirib begona ma'lumotga kirish (IDOR): `/orders/15` o'rniga `/orders/16`. Foydalanuvchi kirgan bo'lishi yetarli emas, resurs **uniki** ekanini ham tekshirish kerak. 4-loyihada bunga alohida to'xtalamiz."),
            ("list", [
                "`GET /posts` — faqat chop etilganlari; qoralamalar `GET /users/me/posts` da.",
                "`PATCH` — `null` rad etiladi (105.3), `updated_at` to'ldiriladi.",
                "Post o'chsa, izohlari ham o'chadi (`ondelete=\"CASCADE\"`, 106.1).",
            ]),
            ("summary", [
                "Egalik tekshiruvi — bog'liqlikda (`OwnPost`), endpoint ichida emas.",
                "Muallif tokendan olinadi, so'rov tanasidan emas.",
                "Kirgan bo'lish yetarli emas: resurs kimniki?",
                "Keyingi dars: testlar va to'liq kod.",
            ]),
        ],
        "exercises": [
            ("Raqamni almashtirib begona ma'lumotga kirish hujumi qisqartmasi?", ["IDOR"]),
            ("Post muallifi qayerdan olinadi?", ["tokendan", "token", "joriy foydalanuvchidan"]),
        ],
        "quiz": [
            ("Egalik tekshiruvini bog'liqlikka chiqarish foydasi?", ["Unutib bo'lmaydi", "Tezroq", "Hujjat uchun", "Majburiy"], "Parametr."),
            ("Mijoz `author: admin` yuborsa?", ["E'tiborsiz — tokendan olinadi", "Admin bo'ladi", "500", "Yangi foydalanuvchi"], "Modelda yo'q."),
            ("IDOR nima?", ["ID almashtirib begona resursga kirish", "SQL in'eksiya", "Parol o'g'irlash", "Virus"], "Egalik tekshirilmagan."),
            ("Qoralamalar ro'yxati qayerda?", ["/users/me/posts", "/posts", "/docs", "Hech qayerda"], "Faqat egasiga."),
            ("`OwnPost` ichida 401 ni kim qaytaradi?", ["CurrentUser bog'liqligi", "get_own o'zi", "Middleware", "Baza"], "Zanjir."),
        ],
    },
    {
        "id": "107.6",
        "title": "Xavfsizlik testlari va to'liq kod",
        "body": [
            ("p", "107.1 dagi jadval va 107.4 dagi soxta tokenlar testga aylandi. Yakuniy loyiha va uni sakkiz joyda buzib ko'rish:"),
            ("code", {
                "files": {"main.py": _MAIN, "test_main.py": _TEST},
                "code": '''import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ASL, TEST = Path("main.py").read_text(encoding="utf8"), Path("test_main.py").read_text(encoding="utf8")
buzishlar = {
    "asl": ("", ""),
    "nom tekshiruvsiz": (r'pattern=r"^[a-zA-Z0-9_]+$", ', ""),
    "katta harf": ("to_lower=True", "to_lower=False"),
    "band nom ushlanmagan": ("except IntegrityError:", "except KeyError:"),
    "parol farqi": ('raise xato_401("Login yoki parol noto\\'g\\'ri")', 'raise xato_401("Parol xato" if user else "Nom yo\\'q")'),
    "muddat shartsiz": ('["sub", "exp"]', '["sub"]'),
    "ValueError": ("(jwt.InvalidTokenError, ValueError)", "jwt.InvalidTokenError"),
    "egalik yo'q": ("    if post.author_id != user.id:\\n        raise HTTPException(status_code=403", "    if False:\\n        raise HTTPException(status_code=403"),
    "qoralama 403": ("(post.author_id != user.id and not post.published)", "False"),
}


def sina(nom: str) -> str:
    eski, yangi = buzishlar[nom]
    if nom != "asl":
        assert eski in ASL, nom
    papka = Path(f"nusxa_{list(buzishlar).index(nom)}")
    papka.mkdir()
    (papka / "main.py").write_text(ASL.replace(eski, yangi) if eski else ASL, encoding="utf8")
    (papka / "test_main.py").write_text(TEST, encoding="utf8")
    p = subprocess.run([sys.executable, "-B", "-m", "pytest", "-v", "-p", "no:cacheprovider", "-W", "ignore"], cwd=papka, capture_output=True, text=True, encoding="utf8")
    yiqildi = sorted({re.sub("test_", "", n) for n in re.findall(r"::(\\w+).* FAILED", p.stdout)})
    return f"{nom}: {yiqildi or 'hammasi o‘tdi'}"


with ThreadPoolExecutor(4) as p:
    for qator in p.map(sina, buzishlar):
        print(qator)''',
                "out": '''asl: hammasi o‘tdi
nom tekshiruvsiz: ['yaroqsiz_royxat_422']
katta harf: ['katta_harf_bilan_qayta_olish_mumkin_emas']
band nom ushlanmagan: ['katta_harf_bilan_qayta_olish_mumkin_emas', 'parallel_royxat_bittasi_otadi']
parol farqi: ['xato_login_bir_xil_javob']
muddat shartsiz: ['yaroqsiz_token_401']
ValueError: ['yaroqsiz_token_401']
egalik yo'q: ['faqat_muallif_tahrirlaydi']
qoralama 403: ['qoralama_begonaga_yoq']''',
                "lines": [(8, "Har qator — bitta xavfsizlik himoyasini olib tashlash."),
                          (25, "Har buzilgan nusxa o'z papkasida — parallel ishga tushirsa bo'ladi."),
                          (35, "Asl kod toza, har buzish esa kamida bitta testni yiqitdi.")],
            }),
            ("p", "Test faylida `SECRET_KEY` `import main` dan **oldin** qo'yilganiga e'tibor bering: aks holda ilova kalitsiz ishga tushmaydi. `ids=[...]` esa har soxta tokenga o'qiladigan nom beradi."),
            ("table", [
                ["Xavfsizlik ro'yxati", "Bu loyihada"],
                ["Parollar Argon2 bilan", "✅"],
                ["Nom va vaqt oshkor bo'lmaydi", "✅ soxta xesh"],
                ["Kalit majburiy va uzun", "✅"],
                ["Egalik va qoralamalar", "✅ 404 / 403"],
                ["Urinishlarni cheklash", "❌ qo'shing"],
                ["Tokenni bekor qilish (logout)", "❌ 39.3 ga qarang"],
                ["HTTPS", "❌ joylashtirishda (90)"],
            ]),
            ("list", [
                "**Oson:** `GET /users/{username}/posts`.",
                "**O'rta:** izohni egasi **yoki** post muallifi o'chira olsin; uch holat uchun test.",
                "**Qiyin:** 5 ta xato urinishdan keyin 1 daqiqa 429 qaytaring (`Retry-After` bilan).",
            ]),
            ("summary", [
                "Ruxsatlar jadvalidagi har katak — test.",
                "Har himoyani olib tashlab, test yiqilishini ko'ring.",
                "Ro'yxatdagi ❌ larni bilib turish — halol muhandislik.",
                "Keyingi mavzu: 4-loyiha — do'kon, ko'p faylli tuzilma.",
            ]),
        ],
        "exercises": [
            ("`parametrize` da har holatga nom beruvchi parametr?", ["ids", "ids="]),
            ("Juda ko'p urinishda qaytadigan status kod?", ["429"]),
        ],
        "quiz": [
            ("`SECRET_KEY` testda qachon qo'yiladi?", ["import main dan oldin", "Test ichida", "Keyin", "Kerak emas"], "Settings import paytida."),
            ("Yiqilmagan buzish nimani bildiradi?", ["Test yetishmaydi", "Kod zo'r", "pytest xato", "Hech narsa"], "Bo'shliq."),
            ("Logout JWT'da?", ["Alohida yechim kerak", "Avtomatik", "Cookie o'chsa yetadi", "Mumkin emas"], "39.3."),
            ("429 bilan foydali header?", ["Retry-After", "Location", "Allow", "ETag"], "Qachon qayta urinish."),
            ("Salbiy testlar nega ko'p?", ["Xavfsizlik — nima BO'LMASLIGI haqida", "Tasodif", "Tezlik", "Talab"], "Rad etish."),
        ],
    },
]

HOMEWORK = [
    "1) Loyihani yozing, `.env` ga o'z kalitingizni yarating va testlarni o'tkazing.",
    "2) `DELETE /comments/{id}`: izoh egasi yoki post muallifi — 204, boshqalar — 403; uchala holatga test.",
    "3) Login urinishlarini cheklashni qo'shing va testlang.",
]

EXTRA = [
    ("Qoralama begonaga?", ["404", "403", "200", "401"], "Borligi ham sir."),
    ("SQLModel `regex=`?", ["Tekshirmadi", "Ishladi", "Xato", "Majburiy"], "pattern ishlating."),
    ("Nom noyobligi?", ["UNIQUE + IntegrityError", "select + if", "Frontend", "regex"], "409."),
    ("Soxta xesh nima uchun?", ["Vaqt bir xil bo'lsin", "Zaxira parol", "Test", "Kesh"], "Nom oshkor bo'lmasin."),
    ("Egalik tekshiruvi qayerda?", ["Bog'liqlikda", "README'da", "Frontend'da", "CSS'da"], "OwnPost."),
]
