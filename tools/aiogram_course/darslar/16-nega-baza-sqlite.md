---
title: Nega baza kerak va SQLite
module: Ma'lumotlar bazasi
goal: Ma'lumotlar bazasi nima uchun kerakligini tushunish, SQLite'ga ulanish va jadval yaratishni bilish.
---
5-modulда foydalanuvchидан ism, yosh, jins so'радик. Ammо bot **o'chиб-yonса**, bu ma'лумотлар **yo'qolади** — FSM xotirада saqlanади (13-dars). Haqiqий botда ma'лумот **doimий** saqlanиши kerak. Shu yerда **ma'лумотlar bazаsи** kerak bo'ladi.

## Muammo: ma'lumot qayerda qoladi?

Hozирча ma'лумотни faqat o'zgaruvчilarда (yoki FSM'да) saqladик. Ularнинг barчаси — **operativ xotirада** (RAM). Bot to'xтаса, qaйtа ishga tushса — hammаsи **tozalanади**.

Haqiqий botда kerak:

- foydalanuvchилар ro'yxати (kim botни ishlатган);
- buyurtмалар, mahsulotlар, sozlамалар;
- statistика...

Bularни **diskда**, doimий saqlаш kerak. Buning uchun — **ma'лумотlar bazаsи** (database, qisqача "baza" yoki "DB").

## Ma'lumotlar bazasi nima

**Baza** — ma'лумотни tartibли, jadval ko'rinishида saqlaydigan tizим. Uni Excel jadvaliга o'xшатiш mumkин:

| id | user_id | ism | yosh |
|----|---------|-----|------|
| 1  | 12345   | Ali | 25   |
| 2  | 67890   | Vali| 30   |

- **jadval** (table) — bitta mavzудаги ma'лумот to'plами (masalan "foydalanuvchилар");
- **ustun** (column) — maydон (id, ism, yosh);
- **qator** (row) — bitta yozуv (bitta foydalanuvchи).

## SQLite — eng oddiy baza

**SQLite** — eng sodда ma'лумотlar bazаsи. Uning afzalligи:

- butun baza — **bitta fayl** (masalan `baza.db`);
- hech narsa **o'rнатiш kerak emas** — Python'да `sqlite3` tayyор keladi;
- kичик va o'rtа botlar uchun **yetarли**.

::: info SQLite va kattaroq bazalar
SQLite — o'rganиш va kичик botlar uchun ideal. Lekin minglaб foydalanuvchи bir vaqtда yozса, u sekинлаshади. Shunда **PostgreSQL** kabi kuchлироq bazага o'тiladi (9-modulда ko'ramiz). Hozир tushunча bir xил — faqat SQLite sodда va bepul, o'rganишга eng mos.
:::

## sqlite3 — ulanish

Python'да SQLite bilan ishlаш uchun `sqlite3` moduli bor (o'рнатiш shart emas):

```python
import sqlite3

# Bazaga ulanamiz (fayl bo'lmasa — yaratiladi)
conn = sqlite3.connect("baza.db")

# Cursor — buyruqlarni bajaradigan "ishchi"
cursor = conn.cursor()
```

Ikки tushunча:

- **connection** (`conn`) — bazага **ulanиш** (fayl bilan bog'lanиш);
- **cursor** — bazага **buyruq yuborадиган** vosita (so'rovlar shu orqали bajarilади).

## SQL — baza bilan gaplashish tili

Bazага buyruq **SQL** (Structured Query Language) tilида beriladi. U oddий inglизchaга o'xшайди:

- `CREATE TABLE` — jadval yaratiш;
- `INSERT` — yozуv qo'шиш;
- `SELECT` — ma'лумот o'qиш;
- `UPDATE` — o'zgaртириш;
- `DELETE` — o'chириш.

Bu darsда `CREATE TABLE` ni, keyинги darsда qolganини ko'ramiz.

## Jadval yaratish

Foydalanuvchилар jadvalини yaratamiz:

```python
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        ism TEXT,
        yosh INTEGER
    )
""")

conn.commit()   # o'zgarishni saqlaymiz
```

Tushunтириш:

- `CREATE TABLE IF NOT EXISTS users` — `users` jadvalини yarat, agar **yo'q bo'lса** (bor bo'lса — tegmа);
- har qatorda: **ustun nomi + turи**:
  - `INTEGER` — butun son;
  - `TEXT` — matn;
- `id INTEGER PRIMARY KEY AUTOINCREMENT` — har yozуvга **avtomatик** o'сиб boradigan noyob raqам (1, 2, 3...). Buni qo'лда berмайsiz — baza o'зи qo'yади.
- `cursor.execute(...)` — SQL buyruqни bajarади;
- `conn.commit()` — o'zgaришни **diskга saqлайди** (busiz o'zgариш yo'qolади).

::: warn commit() ni unutmang
Baza o'zgариши (`INSERT`, `CREATE`, `UPDATE`, `DELETE`) `conn.commit()` chaqirилгунча **diskга yozilмайди**. Agar `commit()` ni unutsangiz, dastur tugагач o'zgариш yo'qolади. Har o'zgaришдан keyин `commit()` qilиш — odат bo'лсин.
:::

## Ulanishni yopish

Ish tugагач ulanишni yopamiz:

```python
conn.close()
```

## To'liq misol

```python
import sqlite3

conn = sqlite3.connect("baza.db")
cursor = conn.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        ism TEXT,
        yosh INTEGER
    )
""")
conn.commit()

print("Jadval tayyor!")
conn.close()
```

Bu kodни ishga tushirsangiz, papkада `baza.db` fayli paydo bo'ladi — ichида bo'sh `users` jadvali bor. Keyинги darsда unga yozуv qo'шamiz va o'qiymiz.

@pytask products jadvalini yaratish
`shop.db` bazasiga ulanib, `products` jadvalini yarating: `id` (avto), `nom` (matn), `narx` (son). O'zgarishni saqlang.
--- kod
import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()

# TODO: products jadvalini yarating, commit qiling, conn.close()
--- yechim
import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, narx INTEGER)")
conn.commit()
conn.close()
--- tekshir
import sqlite3
conn = sqlite3.connect("shop.db")
cols = [r[1] for r in conn.execute("PRAGMA table_info(products)").fetchall()]
conn.close()
ok("id" in cols, "id ustuni bo'lsin")
ok("nom" in cols, "nom ustuni bo'lsin")
ok("narx" in cols, "narx ustuni bo'lsin")
@end

@test
? Nega oddiy o'zgaruvchilar yoki FSM ma'lumotni doimiy saqlash uchun yaramaydi?
+ Ular xotirada (RAM) turadi; bot o'chsa ma'lumot yo'qoladi
- Ular juda sekin
- Ular faqat matn saqlaydi
- Ular pulli
> Doimiy saqlash uchun ma'lumot diskdagi bazaga yoziladi.

? Ma'lumotlar bazasini qanday tasavvur qilish mumkin?
+ Tartibli jadval(lar) — ustun va qatorlardan iborat
- Bitta uzun matn
- Rasm to'plami
- Video fayl
> Jadval = ustunlar (maydonlar) + qatorlar (yozuvlar).

? SQLite'ning asosiy afzalligi nima?
+ Butun baza bitta fayl, o'rnatish shart emas (sqlite3 Python'da bor)
- Eng tez baza
- Faqat Windows'da ishlaydi
- Cheksiz foydalanuvchi
> SQLite sodda, bepul va kichik botlar uchun yetarli.

? `sqlite3.connect("baza.db")` nima qiladi?
+ Bazaga ulanadi; fayl bo'lmasa yaratadi
- Faqat o'qiydi
- Jadval yaratadi
- Faylni o'chiradi
> `connect` baza fayliga ulanish (connection) ochadi.

? Cursor nima vazifa bajaradi?
+ Bazaga SQL buyruqlarni yuboradi (so'rovlarni bajaradi)
- Faylni saqlaydi
- Botni ishga tushiradi
- Rasm chizadi
> Cursor — buyruqlarni bajaradigan vosita.

? Jadval yaratish uchun qaysi SQL buyrug'i ishlatiladi?
+ `CREATE TABLE`
- `INSERT`
- `SELECT`
- `MAKE TABLE`
> `CREATE TABLE IF NOT EXISTS ...` jadval yaratadi (bor bo'lsa tegmaydi).

? `id INTEGER PRIMARY KEY AUTOINCREMENT` nimani bildiradi?
+ Har yozuvga avtomatik o'suvchi noyob raqam (baza o'zi qo'yadi)
- Foydalanuvchi ismini
- Matn ustunini
- Yoshni
> Bu ustunni qo'lda to'ldirmaysiz; baza 1, 2, 3... deb beradi.

? Baza o'zgarishi (INSERT/CREATE/UPDATE) diskga qachon yoziladi?
+ `conn.commit()` chaqirilganda
- Darhol, avtomatik
- Dastur tugaganda
- conn.close() da
> `commit()` ni unutsangiz o'zgarishlar saqlanmay yo'qoladi.
@end
