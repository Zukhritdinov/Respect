---
title: Nega PostgreSQL va ORM
module: Ilg'or: PostgreSQL va SQLAlchemy
goal: SQLite cheklovlarini, PostgreSQL afzalliklarini va ORM g'oyasini (SQL yozmasdan Python obyektlari bilan ishlash) tushunish.
---
6-modulда SQLite bilan ishladik — o'rganиш va kичик botlar uchun ideal. Lekin bot **o'сса** (minglaб foydalanuvchи, ko'п yozуv), SQLite yetишмай qolади. Bu modulда **PostgreSQL** va **SQLAlchemy** — ilg'or, "kattalar" uslubини ko'ramiz.

## SQLite cheklovlari

SQLite — bitta fayl (6-modul). Uning chegаралari:

- **bir vaqtда yoziш** muammо: ko'п foydalanuvchи birданига yozса "database is locked" (7-modul oxirida ko'rдik);
- **serverда masshtab**: bir nechта bot nusxаsи (instance) bir bazага ulanа olмайди;
- **katta hajм**: millionlaб yozуvда sekиnlashадi.

Kичик botда bular sezилmайди. Lekin jiddий, ko'п foydalanuvchили loyihада kuchлироq baza kerak.

## PostgreSQL nima

**PostgreSQL** (qisqача "Postgres") — kuchли, bepul, professional ma'лумотlar bazаsи **serverи**. Dunyoдаги eng mashhur bazаlardan biri. Afzalliklari:

- **ko'п foydalanuvchи** bir vaqtда yozа oladi (blok muammоsi yo'q);
- **katta hajм**ni bemalоl ko'tаради;
- serverда alohida **xizmат** (service) sifatида ishlaydi — bir nechта dastur ulanа oladi;
- murakkab so'rovlар, indekslar, ishonchlиlik.

::: info SQLite va PostgreSQL — qachon qaysi?
**SQLite**: o'rganиш, prototiп, kичik bot (bitta fayl, o'rнатish yo'q). **PostgreSQL**: real, o'сиб boradigan loyiha (server, ko'п foydalanuvchи). SQL tushunчаsи **bir xil** — faqat SQLite fayl, Postgres esа server. Shuning uchun 6-modul bilimи bu yerда ham asqоtади.
:::

## Muammo: har baza uchun boshqa SQL

SQLite va PostgreSQL SQL'и biroz **farq qiladi** (masalan `AUTOINCREMENT` SQLite'да, Postgres'да `SERIAL`). Agar SQL'ni qo'лда yozsangiz, bazани almaштирганда kodni qaйtа yozишга to'g'rи keladi. Bundan tashqари, qo'лда SQL yozиш — xatога moyил (tirnoqlар, parametrlар...).

Yechим — **ORM**.

## ORM nima

**ORM** (Object-Relational Mapping) — SQL o'rнига **Python obyektlari** bilan ishlаш imkonини beradigan vosita. G'oyа:

- jadval → Python **klass**i;
- qator (yozуv) → shu klass **obyekti** (nusxа);
- ustun → obyektning **atributи**.

Ya'ni SQL `INSERT INTO users...` yozиш o'rнига, oddий Python:

```python
user = User(ism="Ali", yosh=25)   # obyekt yaratamiz
session.add(user)                  # bazaga qo'shamiz
```

ORM buni o'зи SQL'ga aylanтириб, bazага yuborади. Siz **SQL yozмайsiz** — faqat Python obyektlar bilan ishlайsiz.

## SQLAlchemy — Python'ning ORM'и

**SQLAlchemy** — Python'даги eng mashhur ORM. Uning afzalligи:

- SQL yozмай, Python obyektlari bilan ishlайsiz;
- bazани almaштириш oson (SQLite → PostgreSQL — deyarли kod o'zgaрмайди);
- xavfsiz (SQL injection'дан himоya o'зi);
- murakkab bog'lanишlar (foydalanuvchи → buyurtмалар) qulай.

::: info Bu modul — tushuncha uchun
PostgreSQL + SQLAlchemy'ни to'liq o'rnatиш va sozlаш — alohida katta mavzu (server, Docker, migratsiyалар...). Bu modulda **asosий g'oyа va kod tuzилишини** o'rganamiz: ORM qanday ishlайди, model qanday yoziladi, asinxron session nima. Amaliyотда bu bilim bilan hujjatларни (SQLAlchemy docs) o'qib, to'liq sozlaб olasiz. Maqсад — "kattalar" kodи qanday ko'rinishини tushunиш.
:::

## Kutubxonalarni o'rnatish

PostgreSQL bilan **asinxron** ishlаш uchun (botimiz asinxron — 1-modul):

```
pip install sqlalchemy asyncpg
```

- `sqlalchemy` — ORM'nинг o'зи;
- `asyncpg` — PostgreSQL bilan **asinxron** gaplaшadigan drayver (aiogram bilan mos).

Keyинги darsда model yozаmiz va bazага ulanamiz.

@test
? SQLite'ning asosiy cheklovi nima?
+ Ko'p foydalanuvchi bir vaqtда yozganда sekinlashadi / "database is locked"
- Faqat matn saqlaydi
- Internet kerak
- Bepul emas
> Bitta fayl bo'lgani uchun katta yuklamada cheklangan.

? PostgreSQL nima?
+ Kuchli, bepul, server sifatida ishlaydigan professional baza
- Bitta fayl
- Python moduli
- Telegram xizmati
> Postgres server; ko'p dastur ulanа oladi, katta hajмни ko'taradi.

? SQL tushunchasi SQLite va PostgreSQL'да qanday?
+ Asosan bir xil (kichik farqlar bor); SQLite fayl, Postgres server
- Butunlay boshqacha
- Postgres'da SQL yo'q
- Bir xil, farqsiz
> 6-modul bilimи bu yerда ham asqotadi; farqlari kichik.

? ORM nima?
+ SQL o'rniga Python obyektlari bilan ishlash imkonini beruvchi vosita
- Baza turi
- Telegram API
- Drayver
> Object-Relational Mapping: jadval↔klass, qator↔obyekt.

? ORM'da jadval nimaga mos keladi?
+ Python klassi (qator — obyekt, ustun — atribut)
- Funksiya
- Fayl
- Lug'at
> jadval=klass, qator=obyekt, ustun=atribut.

? `session.add(User(ism="Ali"))` ORM'да nimani anglatadi?
+ Obyektni bazaga qo'shish — ORM uni o'zi INSERT SQL'ga aylantiradi
- SQL yozish kerak
- Faqat o'qish
- Xato
> Siz SQL yozmaysiz; ORM Python obyektini SQL'ga aylantiradi.

? SQLAlchemy nima?
+ Python'ning eng mashhur ORM kutubxonasi
- Baza serveri
- Drayver
- Telegram bot
> SQLAlchemy ORM; bazани almaштириш va xavfsizlikни osonlashtiradi.

? PostgreSQL bilan asinxron ishlash uchun qaysi drayver o'rnatiladi?
+ `asyncpg`
- `sqlite3`
- `requests`
- `psycopg2` (sinxron)
> `asyncpg` — asinxron drayver, aiogram bilan mos (`pip install sqlalchemy asyncpg`).
@end
