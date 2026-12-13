---
title: Ma'lumot yozish va o'qish
module: Ma'lumotlar bazasi
goal: INSERT bilan yozuv qo'shish, SELECT bilan o'qish va parametrlarni xavfsiz uzatishni bilish.
---
O'tган darsда `users` jadvalini yaratдик. Endi unга ma'лумот **yozамiz** (`INSERT`) va **o'qiymiz** (`SELECT`). Yana eng muhim xavfsizlик qoidаsини — **parametrли so'rovlar**ни o'rganamiz.

## INSERT — yozuv qo'shish

Jadvalга yangи qator qo'шиш — `INSERT`:

```python
cursor.execute(
    "INSERT INTO users (user_id, ism, yosh) VALUES (?, ?, ?)",
    (12345, "Ali", 25)
)
conn.commit()
```

Tushunтириш:

- `INSERT INTO users (user_id, ism, yosh)` — `users` jadvaliга, shu uchта ustunга;
- `VALUES (?, ?, ?)` — qiymatlар o'rнида **`?`** (savol belgisи) qo'yamiz;
- ikkинchi argument `(12345, "Ali", 25)` — `?` lar o'rнига qo'yилadigan qiymatlар, tartiб bilan;
- `id` ni yozмадик — u `AUTOINCREMENT`, baza o'зи qo'yади.

::: warn Qiymatlarni HECH QACHON to'g'ridan-to'g'ri yozmang!
Mana bunday yozмаng:
```python
# XAVFLI — hech qachon!
cursor.execute(f"INSERT INTO users (ism) VALUES ('{ism}')")
```
Agar `ism` foydalanuvчидан kelса, u ichига **zararли SQL** joylаб bazаngizni buzиши yoki o'chиришi mumkin (bu "SQL injection" hujumi). Doim **`?`** ishlатинг va qiymatlарни ikkинchi argumentда tuple bilan bering — baza ularни **xavfsiz** qo'yади:
```python
# XAVFSIZ
cursor.execute("INSERT INTO users (ism) VALUES (?)", (ism,))
```
Bitta qiymat bo'lса ham tuple yozинг: `(ism,)` — vergul muhim!
:::

## SELECT — o'qish

Ma'лумотни o'qиш — `SELECT`. Barcha foydalanuvchиларни olиш:

```python
cursor.execute("SELECT * FROM users")
qatorlar = cursor.fetchall()

for qator in qatorlar:
    print(qator)
```

- `SELECT * FROM users` — `users` dan **barcha** (`*`) ustunlar;
- `cursor.fetchall()` — natijаni **ro'yxат** qilib qaytаради;
- har `qator` — bu **tuple**: `(1, 12345, "Ali", 25)` (id, user_id, ism, yosh tartibида).

## Bitta yozuvni olish: fetchone + WHERE

Ko'пинча **bitta** foydalanuvчини qidиramiz — `WHERE` (shart) bilan:

```python
cursor.execute("SELECT * FROM users WHERE user_id = ?", (12345,))
qator = cursor.fetchone()

if qator:
    print("Topildi:", qator)
else:
    print("Bunday foydalanuvchi yo'q")
```

- `WHERE user_id = ?` — faqat `user_id` 12345 ga teng qatorни;
- `cursor.fetchone()` — faqat **bitta** qator qaytаради (yoki topилмаса `None`);
- shuning uchun `if qator:` bilan tekshирамiz.

## Faqat kerakli ustunlarni olish

`*` o'rнига aniq ustun nomларини yozса, faqat ularни qaytаради:

```python
cursor.execute("SELECT ism, yosh FROM users WHERE user_id = ?", (12345,))
qator = cursor.fetchone()   # ("Ali", 25) — faqat ism va yosh
```

## UPDATE va DELETE (qisqacha)

To'liqлik uchun:

```python
# O'zgartirish
cursor.execute("UPDATE users SET yosh = ? WHERE user_id = ?", (26, 12345))
conn.commit()

# O'chirish
cursor.execute("DELETE FROM users WHERE user_id = ?", (12345,))
conn.commit()
```

`UPDATE` va `DELETE` da ham `WHERE` **muhim** — busiz **hamма** qatorга ta'sir qiladi!

::: warn WHERE'siz UPDATE/DELETE — xavfli
`DELETE FROM users` (WHERE siz) — **butun** jadvalni o'chirади. `UPDATE users SET yosh = 0` — **hammаning** yoshini 0 qiladi. Doim `WHERE` bilan aniq qatorни ko'rsатинг.
:::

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

# Yozamiz
cursor.execute(
    "INSERT INTO users (user_id, ism, yosh) VALUES (?, ?, ?)",
    (12345, "Ali", 25)
)
conn.commit()

# O'qiymiz
cursor.execute("SELECT * FROM users WHERE user_id = ?", (12345,))
print(cursor.fetchone())    # (1, 12345, 'Ali', 25)

conn.close()
```

@pytask INSERT va SELECT (parametrli)
`products` jadvaliga mahsulot qo'shing ("Olma", 5000), so'ng uni o'qing. **Parametrli** (`?`) so'rov ishlating.
--- kod
import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, narx INTEGER)")

# TODO: Olma, 5000 ni qo'shing (parametrli), commit qiling
--- yechim
import sqlite3

conn = sqlite3.connect("shop.db")
cursor = conn.cursor()
cursor.execute("CREATE TABLE IF NOT EXISTS products (id INTEGER PRIMARY KEY AUTOINCREMENT, nom TEXT, narx INTEGER)")
cursor.execute("INSERT INTO products (nom, narx) VALUES (?, ?)", ("Olma", 5000))
conn.commit()
cursor.execute("SELECT * FROM products WHERE nom = ?", ("Olma",))
print(cursor.fetchone())
--- tekshir
import sqlite3
conn = sqlite3.connect("shop.db")
rows = conn.execute("SELECT nom, narx FROM products WHERE nom='Olma'").fetchall()
conn.close()
ok(len(rows) >= 1, "'Olma' mahsuloti qo'shilsin")
ok(bool(rows) and rows[0][1] == 5000, "narxi 5000 bo'lsin")
ok("?" in src, "parametrli so'rov (?) ishlating — f-string EMAS (SQL injection!)")
@end

@test
? Jadvalga yangi yozuv qo'shish uchun qaysi SQL buyrug'i?
+ `INSERT`
- `SELECT`
- `ADD`
- `CREATE`
> `INSERT INTO ... VALUES (...)` yangi qator qo'shadi.

? `INSERT INTO users (user_id, ism) VALUES (?, ?)` da `?` nima?
+ Qiymat o'rniga qo'yiladigan xavfsiz o'rin (parametr)
- Noma'lum ustun
- Xato belgisi
- Avtomatik raqam
> `?` o'rniga qiymatlar ikkinchi argumentда tuple bilan beriladi.

? Nega qiymatlarni f-string bilan to'g'ridan-to'g'ri SQL'ga yozish xavfli?
+ SQL injection — foydalanuvchi zararli SQL joylab bazani buzishi mumkin
- Sekin ishlaydi
- Xato chiqaradi
- Hech qanday farqi yo'q
> Doim `?` va tuple ishlating — baza qiymatlarni xavfsiz qo'yadi.

? Bitta qiymatli tuple qanday yoziladi?
+ `(ism,)` — vergul bilan
- `(ism)`
- `[ism]`
- `ism`
> Vergulsiz `(ism)` oddiy qavs bo'ladi, tuple emas.

? `cursor.fetchall()` nima qaytaradi?
+ Barcha mos qatorlarni ro'yxat sifatida
- Bitta qator
- Qatorlar sonini
- None
> `fetchall()` barcha natijani ro'yxatда beradi; har element — tuple.

? `cursor.fetchone()` hech narsa topmasa nima qaytaradi?
+ `None`
- Bo'sh ro'yxat
- 0
- Xato
> Shuning uchun `if qator:` bilan tekshiriladi.

? Aniq bitta foydalanuvchini qidirish uchun SELECT'ga nima qo'shiladi?
+ `WHERE user_id = ?`
- `ONLY 1`
- `LIMIT`
- `FIRST`
> `WHERE` shart qatorlarni filtrlaydi.

? `DELETE FROM users` (WHERE'siz) nima qiladi?
+ Butun jadvaldagi hamma qatorni o'chiradi
- Bitta qatorni o'chiradi
- Hech narsa
- Xato beradi
> WHERE'siz UPDATE/DELETE hamma qatorga ta'sir qiladi — doim WHERE bilan ishlang.
@end
